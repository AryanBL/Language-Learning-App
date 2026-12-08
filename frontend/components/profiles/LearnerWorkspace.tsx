"use client";

import Link from "next/link";
import { useState } from "react";
import SignOut from "@/components/SignOut";
import { ApiError, api } from "@/lib/api";
import { corrections, interests, languages, purposes, skills } from "@/lib/profiles";
import type { Interface, Preferences, Profile, Settings, Workspace } from "@/lib/profiles";
import Diagnostics from "./Diagnostics";
import LearningPlan from "./LearningPlan";
import ThreeSkill from "./ThreeSkill";
import ProfileForm from "./ProfileForm";
import type { FormValues } from "./ProfileForm";
import { strings } from "./copy";

export default function LearnerWorkspace({ initial }: { initial: Workspace }) {
  const [state, setState] = useState(initial);
  const [mode, setMode] = useState<FormValues["mode"] | null>(null);
  const [pending, setPending] = useState(false);
  const [notice, setNotice] = useState<"saved" | "error" | "duplicate" | "invalid" | "session" | null>(null);
  const locale = state.interface_language;
  const t = strings(locale);
  const display = locale === "fa" ? 1 : 0;
  const active = state.profiles.find((item) => item.id === state.active_profile_id) ?? state.profiles[0];
  const view = active ? mode : "create";

  async function change(operation: () => Promise<void>) {
    setNotice(null);
    setPending(true);
    try {
      await operation();
      setNotice("saved");
    } catch (cause) {
      const status = cause instanceof ApiError ? cause.status : 0;
      if (status === 409) setNotice("duplicate");
      else if (status === 422) setNotice("invalid");
      else if (status === 401 || status === 403) setNotice("session");
      else setNotice("error");
    } finally {
      setPending(false);
    }
  }

  function updateSettings(path: string, values: object) {
    void change(async () => {
      const settings = await api<Settings>(path, {
        method: "PATCH", body: JSON.stringify(values),
      });
      setState((previous) => ({ ...previous, ...settings }));
    });
  }

  function save(values: FormValues) {
    void change(async () => {
      if (values.mode === "create") {
        const { learning_language, support_language, preferences } = values;
        const profile = await api<Profile>("/api/profiles", {
          method: "POST",
          body: JSON.stringify({ learning_language, support_language, preferences }),
        });
        setState((previous) => ({
          ...previous, profiles: [...previous.profiles, profile], active_profile_id: profile.id,
        }));
      } else if (active) {
        const path = `/api/profiles/${active.id}`;
        let updated: Profile;
        if (values.mode === "support") {
          updated = await api<Profile>(path, {
            method: "PATCH", body: JSON.stringify({ support_language: values.support_language }),
          });
        } else {
          const preferences = await api<Preferences>(`${path}/preferences`, {
            method: "PUT", body: JSON.stringify(values.preferences),
          });
          updated = { ...active, preferences };
        }
        setState((previous) => ({
          ...previous, profiles: previous.profiles.map((item) => item.id === updated.id ? updated : item),
        }));
      }
      setMode(null);
    });
  }

  function open(next: FormValues["mode"] | null) {
    setNotice(null);
    setMode(next);
  }

  return <section className="learner-workspace" lang={locale} dir={locale === "fa" ? "rtl" : "ltr"}
    aria-labelledby="workspace-heading">
    <header className="workspace-header">
      <h1 id="workspace-heading">{t("workspace")}</h1>
      <nav className="profile-actions" aria-label={t("nav")}>
        <div className="profile-fields">
          <label htmlFor="interface-language">{t("interface")}</label>
          <select id="interface-language" value={locale} disabled={pending || !!mode}
            onChange={(event) => updateSettings("/api/me/settings", {
              interface_language: event.target.value as Interface,
            })}>
            <option value="en" lang="en">English</option>
            <option value="fa" lang="fa" dir="rtl">فارسی</option>
          </select>
        </div>
        <SignOut label={t("signOut")} pendingLabel={t("signingOut")} errorLabel={t("error")} disabled={pending} />
      </nav>
    </header>
    <div className="workspace-notice">
      {pending && <p role="status">{t("saving")}</p>}
      {notice && <p role={notice === "saved" ? "status" : "alert"}
        className={notice === "saved" ? "success" : "error"}>
        {t(notice)} {notice === "session" && <Link href="/login">{t("login")}</Link>}
      </p>}
    </div>
    <div className="workspace-grid">
      {active && <aside className="workspace-card profile-selector">
        <h2>{t("profiles")}</h2>
        <div className="profile-fields">
          <label htmlFor="active-profile">{t("active")}</label>
          <select id="active-profile" value={active.id} disabled={pending || !!mode}
            onChange={(event) => updateSettings("/api/me/active-profile", { profile_id: event.target.value })}>
            {state.profiles.map((profile) => <option key={profile.id} value={profile.id}>
              {languages[profile.learning_language][display]}
            </option>)}
          </select>
        </div>
        {state.profiles.length < Object.keys(languages).length && <button type="button" className="secondary"
          disabled={pending || !!mode} onClick={() => open("create")}>{t("add")}</button>}
      </aside>}
      <div className="workspace-card">
        {view ? <>
          <h2>{view === "create" ? t(active ? "add" : "first") : t(view === "support" ? "editSupport" : "editStudy")}</h2>
          {view === "create" && <p>{t("choose")}</p>}
          <ProfileForm key={`${view}:${active?.id ?? ""}`} locale={locale} mode={view}
            profile={view === "create" ? undefined : active}
            used={state.profiles.map((profile) => profile.learning_language)}
            pending={pending} onCancel={active ? () => open(null) : undefined} onSave={save} />
        </> : <ProfileSummary profile={active} locale={locale} pending={pending} onEdit={open} />}
      </div>
    </div>
    {active && !view && <LearningWorkspace key={active.id} profile={active.id} locale={locale} />}
  </section>;
}

function LearningWorkspace({ profile, locale }: { profile: string; locale: Interface }) {
  const [refresh, setRefresh] = useState(0);
  return <>
    <ThreeSkill profile={profile} locale={locale} onReport={() => setRefresh(count => count + 1)} />
    <LearningPlan profile={profile} locale={locale} refresh={refresh} />
    <details className="workspace-card previous-diagnostics" open>
      <summary>{locale === "fa" ? "ارزیابی‌های مستقل" : "Individual skill diagnostics"}</summary>
      <Diagnostics profile={profile} locale={locale} />
    </details>
  </>;
}

function ProfileSummary({ profile, locale, pending, onEdit }: {
  profile: Profile;
  locale: Interface;
  pending: boolean;
  onEdit: (mode: "support" | "preferences") => void;
}) {
  const t = strings(locale);
  const display = locale === "fa" ? 1 : 0;
  const preferences = profile.preferences;
  const target = profile.learning_language;
  const rows = preferences ? [
    [t("purpose"), purposes[preferences.purpose][display]],
    [t("minutes"), new Intl.NumberFormat(locale).format(preferences.daily_minutes)],
    [t("skills"), preferences.target_skills.map((skill) => skills[skill][display]).join(locale === "fa" ? "، " : ", ")],
    [t("interests"), preferences.interests.map((interest) => interests[interest][display]).join(locale === "fa" ? "، " : ", ") || t("none")],
    [t("corrections"), corrections[preferences.correction][display]],
  ] : [];
  return <>
    <h2>{languages[target][display]}</h2>
    <dl className="profile-details">
      <div><dt>{t("learning")}</dt><dd>{languages[target][display]}</dd></div>
      <div><dt>{t("support")}</dt><dd>{languages[profile.support_language][display]}</dd></div>
    </dl>
    <h3>{t("study")}</h3>
    {preferences ? <dl className="profile-details">
      {rows.map(([label, value]) => <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}
    </dl> : <p>{t("noPreferences")}</p>}
    <div className="profile-sample">
      <h3>{t("sample")}</h3>
      <p lang={target} dir="ltr">{languages[target][2]}</p>
    </div>
    <div className="profile-actions">
      <button type="button" disabled={pending} onClick={() => onEdit("preferences")}>{t("editStudy")}</button>
      <button type="button" className="secondary" disabled={pending} onClick={() => onEdit("support")}>
        {t("editSupport")}
      </button>
    </div>
  </>;
}
