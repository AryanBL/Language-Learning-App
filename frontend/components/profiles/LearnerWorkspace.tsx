"use client";

import Link from "next/link";
import { ChevronDown, ClipboardCheck, LayoutGrid, Map, Settings2, Target } from "lucide-react";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import Appearance, { useDocumentLocale } from "@/components/Appearance";
import Brand from "@/components/Brand";
import SignOut from "@/components/SignOut";
import { Notice } from "@/components/Status";
import { ApiError, api } from "@/lib/api";
import { corrections, interests, languages, purposes, skills } from "@/lib/profiles";
import type { Interface, Preferences, Profile, Settings, Workspace } from "@/lib/profiles";
import Diagnostics from "./Diagnostics";
import LearningPlan from "./LearningPlan";
import ThreeSkill from "./ThreeSkill";
import ProfileForm from "./ProfileForm";
import type { FormValues } from "./ProfileForm";
import { strings } from "./copy";

import { showSection, watchSection } from "./sections";

export default function LearnerWorkspace({ initial }: { initial: Workspace }) {
  const [state, setState] = useState(initial);
  const [mode, setMode] = useState<FormValues["mode"] | null>(null);
  const [pending, setPending] = useState(false);
  const saving = useRef(false);
  const [notice, setNotice] = useState<"saved" | "error" | "duplicate" | "invalid" | "session" | null>(null);
  const [sectionsOpen, setSectionsOpen] = useState(false);
  const locale = state.interface_language;
  useDocumentLocale(locale);
  const t = strings(locale);
  const display = locale === "fa" ? 1 : 0;
  const active = state.profiles.find((item) => item.id === state.active_profile_id) ?? state.profiles[0];
  const view = active ? mode : "create";
  const nav = [
    { href: "#overview", label: t("overview"), icon: LayoutGrid },
    { href: "#diagnostic", label: t("diagnostic"), icon: ClipboardCheck },
    { href: "#roadmap", label: t("roadmap"), icon: Map },
    { href: "#practice", label: t("practice"), icon: Target },
    { href: "#settings", label: t("settings"), icon: Settings2 },
  ];
  const hash = useSyncExternalStore(watchSection, () => location.hash, () => "");
  const section = nav.find(item => item.href === hash) ?? nav[0];
  const main = useRef<HTMLElement>(null);
  useEffect(() => {
    if (!hash) return;
    main.current?.focus({ preventScroll: true });
    window.scrollTo(0, 0);
    document.querySelectorAll<HTMLAudioElement>("audio").forEach(audio => {
      if (audio.closest("[hidden]")) audio.pause();
    });
  }, [hash]);

  async function change(operation: () => Promise<void>) {
    if (saving.current) return;
    saving.current = true;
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
      saving.current = false;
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
        showSection("overview");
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

  return <div className="learner-workspace" lang={locale} dir={locale === "fa" ? "rtl" : "ltr"}>
    <a className="skip-link" href="#learning-content" onClick={event => {
      event.preventDefault();
      main.current?.focus();
    }}>{t("skip")}</a>
    <header className="workspace-header">
      <div className="workspace-frame workspace-bar">
        <Brand href="/dashboard" />
        <div className="profile-actions account-controls" role="group" aria-label={t("nav")}>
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
          <Appearance locale={locale} />
          <SignOut label={t("signOut")} pendingLabel={t("signingOut")} errorLabel={t("error")} disabled={pending} />
        </div>
      </div>
    </header>
    <div className={`workspace-frame workspace-grid ${active ? "" : "onboarding-grid"}`}>
      {active && <aside className="workspace-sidebar">
        <div className="workspace-card profile-selector">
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
            disabled={pending || !!mode} onClick={() => {
              open("create");
              showSection("settings");
              setSectionsOpen(false);
            }}>{t("add")}</button>}
        </div>
        <button type="button" className="sections-toggle secondary" aria-expanded={sectionsOpen}
          aria-controls="workspace-nav" onClick={() => setSectionsOpen(open => !open)}>
          {section.label}<ChevronDown size={16} aria-hidden="true" />
        </button>
        <nav id="workspace-nav" data-open={sectionsOpen} className="workspace-nav" aria-label={t("sections")}>
          {nav.map(({ href, label, icon: Icon }) => <a key={href} href={href}
            aria-current={section.href === href ? "page" : undefined} onClick={() => setSectionsOpen(false)}>
            <Icon size={19} aria-hidden="true" />{label}
          </a>)}
        </nav>
      </aside>}
      <main ref={main} id="learning-content" tabIndex={-1} data-learning-language={active?.learning_language} className="workspace-content">
        <div className={active && section.href !== "#overview" ? "screen-reader" : "workspace-intro"}>
          {active && <p className="eyebrow"><span /> {languages[active.learning_language][display]}</p>}
          <h1>{active ? section.href === "#overview" ? t("workspace") : section.label : t("first")}</h1>
          {!active && <p>{t("choose")}</p>}
        </div>
        <div className="workspace-notice">
          {pending && <Notice>{t("saving")}</Notice>}
          {notice && <Notice tone={notice === "saved" ? "success" : "error"}>
            {t(notice)} {notice === "session" && <Link href="/login">{t("login")}</Link>}
          </Notice>}
        </div>
        {active && <LearningWorkspace key={active.id} profile={active.id} locale={locale} section={section.href} />}
        <section hidden={!!active && section.href !== "#settings"} className="workspace-card settings-card" id="settings" tabIndex={-1} aria-labelledby="settings-title">
          <h2 id="settings-title">{view === "create" ? t(active ? "add" : "onboarding") :
            view ? t(view === "support" ? "editSupport" : "editStudy") : t("settings")}</h2>
          {view ? <ProfileForm key={`${view}:${active?.id ?? ""}`} locale={locale} mode={view}
            profile={view === "create" ? undefined : active}
            used={state.profiles.map((profile) => profile.learning_language)}
            pending={pending} onCancel={active ? () => open(null) : undefined} onSave={save} /> :
            active && <ProfileSummary profile={active} locale={locale} pending={pending} onEdit={open} />}
        </section>
      </main>
    </div>
  </div>;
}

function LearningWorkspace({ profile, locale, section }: { profile: string; locale: Interface; section: string }) {
  const [refresh, setRefresh] = useState(0);
  const [opened, setOpened] = useState(false);
  const [hasReport, setHasReport] = useState(false);
  const [planReady, setPlanReady] = useState(false);
  return <>
    <ThreeSkill profile={profile} locale={locale} section={section} planReady={planReady}
      onHistory={setHasReport} onReport={() => setRefresh(count => count + 1)} />
    <LearningPlan profile={profile} locale={locale} refresh={refresh} section={section}
      hasReport={hasReport} onPlan={setPlanReady} />
    <details hidden={section !== "#diagnostic"} className="workspace-card previous-diagnostics" onToggle={event => {
      if (event.currentTarget.open) setOpened(true);
    }}>
      <summary>{locale === "fa" ? "ارزیابی‌های مستقل" : "Individual skill diagnostics"}</summary>
      {opened && <Diagnostics profile={profile} locale={locale} />}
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
    <dl className="profile-details">
      <div><dt>{t("learning")}</dt><dd>{languages[target][display]}</dd></div>
      <div><dt>{t("support")}</dt><dd>{languages[profile.support_language][display]}</dd></div>
    </dl>
    <h3>{t("study")}</h3>
    {preferences ? <dl className="profile-details">
      {rows.map(([label, value]) => <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}
    </dl> : <p>{t("noPreferences")}</p>}
    <div className="profile-actions">
      <button type="button" disabled={pending} onClick={() => onEdit("preferences")}>{t("editStudy")}</button>
      <button type="button" className="secondary" disabled={pending} onClick={() => onEdit("support")}>
        {t("editSupport")}
      </button>
    </div>
  </>;
}
