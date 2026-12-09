import { cookies } from "next/headers";
import PublicShell from "@/components/PublicShell";

export default async function PublicLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const locale = (await cookies()).get("interface-locale")?.value === "fa" ? "fa" : "en";
  return <PublicShell initial={locale}>{children}</PublicShell>;
}
