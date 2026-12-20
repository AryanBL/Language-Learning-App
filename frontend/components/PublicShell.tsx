"use client";

import Link from "next/link";
import { Check, ChevronDown, Languages } from "lucide-react";
import { usePathname } from "next/navigation";
import { createContext, useContext, useRef, useState, type ReactNode } from "react";
import type { Interface } from "@/lib/profiles";
import Brand from "./Brand";
import Appearance, { useDocumentLocale } from "./Appearance";

const LocaleContext = createContext<Interface>("en");
export function usePublicCopy() {
  const locale = useContext(LocaleContext);
  return { locale, t: (en: string, fa: string) => locale === "fa" ? fa : en };
}

export default function PublicShell({ initial, children }: { initial: Interface; children: ReactNode }) {
  const [locale, setLocale] = useState(initial);
  const trigger = useRef<HTMLButtonElement>(null);
  const picker = useRef<HTMLDivElement>(null);
  useDocumentLocale(locale);
  const fa = locale === "fa";
  const path = usePathname();
  return <LocaleContext.Provider value={locale}>
    <a className="skip-link" href="#main-content">{fa ? "رفتن به محتوا" : "Skip to content"}</a>
    <header className="site-header"><div className="site-frame header-inner">
      <Brand />
      <nav className="site-sections" aria-label={fa ? "بخش‌های صفحه" : "Page sections"}>
        <Link href="/#how-it-works">{fa ? "روش یادگیری" : "How it works"}</Link>
        <Link href="/#sample-report">{fa ? "نمونهٔ گزارش" : "Sample report"}</Link>
      </nav>
      <nav className="account-nav" aria-label={fa ? "حساب کاربری" : "Account"}>
        <button ref={trigger} type="button" className="locale-control" popoverTarget="language-picker"
          aria-label={fa ? "فارسی، زبان سایت" : "EN, site language: English"}
          onKeyDown={event => {
            if (event.key === "ArrowDown" || event.key === "ArrowUp") {
              event.preventDefault();
              picker.current?.showPopover();
            }
          }}>
          <Languages size={18}/>{fa ? "فارسی" : "EN"}<ChevronDown size={14}/>
        </button>
        <div ref={picker} id="language-picker" popover="auto" role="group"
          aria-label={fa ? "زبان سایت" : "Site language"}
          onBeforeToggle={event => {
            if (event.newState !== "open" || !trigger.current) return;
            const rect = trigger.current.getBoundingClientRect();
            event.currentTarget.style.setProperty("--trigger-center", `${rect.left + rect.width / 2}px`);
            event.currentTarget.style.setProperty("--trigger-bottom", `${rect.bottom}px`);
          }}
          onToggle={event => {
            if (event.newState === "open") {
              event.currentTarget.querySelector<HTMLButtonElement>('[aria-pressed="true"]')?.focus();
            }
          }}
          onKeyDown={event => {
            const items = Array.from(event.currentTarget.querySelectorAll("button"));
            const index = items.indexOf(document.activeElement as HTMLButtonElement);
            if (event.key === "Tab") {
              event.currentTarget.hidePopover();
              trigger.current?.focus();
              return;
            }
            if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key)) return;
            event.preventDefault();
            const next = event.key === "Home" ? 0 : event.key === "End" ? items.length - 1
              : (index + (event.key === "ArrowDown" ? 1 : -1) + items.length) % items.length;
            items[next].focus();
          }}>
          {(["en", "fa"] as const).map(language => <button key={language} type="button" lang={language}
            aria-pressed={language === locale} popoverTarget="language-picker" popoverTargetAction="hide"
            onClick={() => { setLocale(language); trigger.current?.focus(); }}>
            {language === "fa" ? "فارسی" : "English"}{locale === language && <Check size={16}/>}
          </button>)}
        </div>
        <Appearance locale={locale} />
        {path !== "/login" && <Link className="public-sign-in" href="/login">{fa ? "ورود" : "Sign in"}</Link>}
        {path !== "/register" && <Link className="button header-cta" href="/register">{fa ? "ساخت حساب" : "Create account"}</Link>}
      </nav>
    </div></header>
    <main id="main-content" tabIndex={-1}>{children}</main>
    <footer className="site-frame site-footer"><Brand /><p>{fa ? "یادگیری مستقل انگلیسی و فرانسوی" : "Independent English and French study"}</p></footer>
  </LocaleContext.Provider>;
}
