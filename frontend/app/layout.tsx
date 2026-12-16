import type { Metadata } from "next";
import { cookies } from "next/headers";
import "./tokens.css";
import "./styles.css";
import "./notebook.css";

export const metadata: Metadata = {
  title: "Lingo Current",
  description: "Find your starting point in English or French and follow a study plan built around your goals.",
};

export default async function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const prefs = await cookies();
  const locale = prefs.get("interface-locale")?.value === "fa" ? "fa" : "en";
  const theme = prefs.get("appearance")?.value;
  return <html lang={locale} dir={locale === "fa" ? "rtl" : "ltr"}
    data-theme={theme === "light" || theme === "dark" ? theme : undefined}>
    <body>{children}</body>
  </html>;
}
