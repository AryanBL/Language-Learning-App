"use client";

import { Moon, Sun } from "lucide-react";
import { useEffect } from "react";
import type { Interface } from "@/lib/profiles";

export function useDocumentLocale(locale: Interface) {
  useEffect(() => {
    document.documentElement.lang = locale;
    document.documentElement.dir = locale === "fa" ? "rtl" : "ltr";
    document.cookie = `interface-locale=${locale}; Path=/; Max-Age=31536000; SameSite=Lax`;
  }, [locale]);
}

export default function Appearance({ locale }: { locale: Interface }) {
  const label = locale === "fa" ? "تغییر حالت روشن یا تیره" : "Switch light or dark theme";
  return <button type="button" className="theme-control" aria-label={label} title={label} onClick={() => {
    const root = document.documentElement;
    const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    document.cookie = `appearance=${root.dataset.theme}; Path=/; Max-Age=31536000; SameSite=Lax`;
  }}>
    <Sun size={18} className="sun" aria-hidden="true" /><Moon size={18} className="moon" aria-hidden="true" />
  </button>;
}
