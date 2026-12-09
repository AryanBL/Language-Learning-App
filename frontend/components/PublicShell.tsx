"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { createContext, useContext, useState, type ReactNode } from "react";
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
        <button type="button" className="locale-control" lang={fa ? "en" : "fa"} onClick={() => setLocale(fa ? "en" : "fa")}>{fa ? "English" : "فارسی"}</button>
        <Appearance locale={locale} />
        {path !== "/login" && <Link className="public-sign-in" href="/login">{fa ? "ورود" : "Sign in"}</Link>}
        {path !== "/register" && <Link className="button header-cta" href="/register">{fa ? "ساخت حساب" : "Create account"}</Link>}
      </nav>
    </div></header>
    <main id="main-content" tabIndex={-1}>{children}</main>
    <footer className="site-frame site-footer"><Brand /><p>{fa ? "یادگیری مستقل انگلیسی و فرانسوی" : "Independent English and French study"}</p></footer>
  </LocaleContext.Provider>;
}
