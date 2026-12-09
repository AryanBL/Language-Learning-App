"use client";

import { ArrowRight, Languages, Target } from "lucide-react";
import { useRef, useState } from "react";
import {
  corrections, interests, languages, options, purposes, skills,
} from "@/lib/profiles";
import type { Interface, Language, Preferences, Profile } from "@/lib/profiles";
import { strings } from "./copy";

export type FormValues =
  | { mode: "support"; support_language: Language }
  | { mode: "preferences"; preferences: Preferences }
  | { mode: "create"; learning_language: Language; support_language: Language; preferences: Preferences };

type Props = {
  locale: Interface;
  mode: "create" | "support" | "preferences";
  profile?: Profile;
  used: Language[];
  pending: boolean;
  onCancel?: () => void;
  onSave: (values: FormValues) => void;
};

export default function ProfileForm({ locale, mode, profile, used, pending, onCancel, onSave }: Props) {
  const t = strings(locale);
  const display = locale === "fa" ? 1 : 0;
  const existing = profile?.preferences;
  const [skillError, setSkillError] = useState(false);
  const [learning, setLearning] = useState<Language | "">(profile?.learning_language ?? "");
  const [support, setSupport] = useState<Language | "">(profile?.support_language ?? "");
  const [step, setStep] = useState(0);
  const form = useRef<HTMLFormElement>(null);
  const creating = mode === "create";

  function showStep(next: number) {
    setStep(next);
    requestAnimationFrame(() => form.current?.querySelector<HTMLElement>(
      next === 0 ? '[name="learning"]:checked' : "#purpose",
    )?.focus());
  }

  return <form ref={form} className="profile-form" aria-busy={pending} onSubmit={(event) => {
    event.preventDefault();
    if (pending || (creating && step === 0)) return;
    if (mode === "support") {
      if (support) onSave({ mode, support_language: support });
      return;
    }
    const fields = new FormData(event.currentTarget);
    const targetSkills = fields.getAll("target_skills") as Preferences["target_skills"];
    setSkillError(targetSkills.length === 0);
    if (!targetSkills.length) {
      event.currentTarget.querySelector<HTMLInputElement>("#skill-reading")?.focus();
      return;
    }
    const preferences: Preferences = {
      purpose: fields.get("purpose") as Preferences["purpose"],
      interests: fields.getAll("interests") as Preferences["interests"],
      daily_minutes: Number(fields.get("daily_minutes")),
      target_skills: targetSkills,
      correction: fields.get("correction") as Preferences["correction"],
    };
    if (mode === "preferences") onSave({ mode, preferences });
    else if (learning && support) onSave({
      mode, learning_language: learning, support_language: support, preferences,
    });
  }}>
    {creating && <ol className="onboarding-steps" aria-label={t("onboarding")}>
      <li aria-current={step === 0 ? "step" : undefined}><Languages size={18} aria-hidden="true" />{t("languageStep")}</li>
      <li aria-current={step === 1 ? "step" : undefined}><Target size={18} aria-hidden="true" />{t("goalsStep")}</li>
    </ol>}
    {mode !== "preferences" && <fieldset className="language-fields" disabled={pending} hidden={creating && step !== 0}>
      {creating && <fieldset className="language-group" aria-describedby="learning-role">
        <legend>{t("learning")}</legend>
        <p id="learning-role">{t("learningHelp")}</p>
        <div className="language-options">{options(languages).map(key => <label key={key}>
          <input type="radio" name="learning" value={key} checked={learning === key}
            disabled={used.includes(key)} onChange={() => setLearning(key)} />
          {languages[key][display]}
        </label>)}</div>
      </fieldset>}
      <fieldset className="language-group" aria-describedby="support-role">
        <legend>{t("support")}</legend>
        <p id="support-role">{t("supportHelp")}</p>
        <div className="language-options">{options(languages).map(key => <label key={key}>
          <input type="radio" name="support" value={key} checked={support === key} onChange={() => setSupport(key)} />
          {languages[key][display]}
        </label>)}</div>
      </fieldset>
      {creating && <div className="profile-actions">
        <button type="button" disabled={!learning || !support} onClick={() => showStep(1)}>
          {t("continue")} <ArrowRight size={17} className="direction-arrow" aria-hidden="true" />
        </button>
        {onCancel && <button type="button" className="secondary" onClick={onCancel}>{t("cancel")}</button>}
      </div>}
    </fieldset>}
    {mode !== "support" && <fieldset className="preference-fields" disabled={pending || (creating && step === 0)}
      hidden={creating && step === 0}>
        <div className="profile-fields">
          <label htmlFor="purpose">{t("purpose")}</label>
          <select id="purpose" name="purpose" required defaultValue={existing?.purpose ?? ""}>
            <option value="">{t("chooseOption")}</option>
            {options(purposes).map((key) => <option key={key} value={key}>{purposes[key][display]}</option>)}
          </select>
        </div>
        <div className="profile-fields">
          <label htmlFor="daily-minutes">{t("minutes")}</label>
          <input type="number" id="daily-minutes" name="daily_minutes" min={5} max={180}
            required defaultValue={existing?.daily_minutes ?? 15} aria-describedby="minute-range" />
          <small id="minute-range">{t("range")}</small>
        </div>
        <fieldset className="profile-choices">
          <legend>{t("interests")}</legend>
          {options(interests).map((key) => <label key={key}>
            <input type="checkbox" name="interests" value={key} defaultChecked={existing?.interests.includes(key)} />
            {interests[key][display]}
          </label>)}
        </fieldset>
        <fieldset className="profile-choices" aria-describedby="skill-help">
          <legend>{t("skills")}</legend>
          <small id="skill-help" role={skillError ? "alert" : undefined}>{t("priorities")}</small>
          {options(skills).map((key) => <label key={key}>
            <input type="checkbox" id={`skill-${key}`} name="target_skills" value={key}
              defaultChecked={existing?.target_skills.includes(key)} onChange={() => setSkillError(false)} />
            {skills[key][display]}
          </label>)}
        </fieldset>
        <div className="profile-fields">
          <label htmlFor="correction">{t("corrections")}</label>
          <select id="correction" name="correction" required defaultValue={existing?.correction ?? ""}
            aria-describedby="correction-help">
            <option value="">{t("chooseOption")}</option>
            {options(corrections).map((key) => <option key={key} value={key}>{corrections[key][display]}</option>)}
          </select>
          <small id="correction-help">{t("correctionHelp")}</small>
        </div>
    </fieldset>}
    {(!creating || step === 1) && <div className="profile-actions profile-submit">
      <button type="submit" disabled={pending || (mode === "support" && !support)}>
        {pending ? t("saving") : creating ? t("create") : t("save")}
      </button>
      {creating && <button type="button" className="secondary" disabled={pending} onClick={() => showStep(0)}>{t("back")}</button>}
      {onCancel && <button type="button" className="secondary" disabled={pending} onClick={onCancel}>{t("cancel")}</button>}
    </div>}
  </form>;
}
