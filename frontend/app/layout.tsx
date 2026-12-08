import type { Metadata } from "next";
import Link from "next/link";
import "./styles.css";

export const metadata: Metadata = {
  title: "Lingo Current",
  description: "Your language learning journey starts here",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body><header className="site-header"><Link className="brand" href="/">✦ Lingo Current</Link><nav aria-label="Main navigation"><Link href="/register">Create account</Link><Link href="/login">Sign in</Link></nav></header><main>{children}</main><footer>Learn at your pace. Your account is ready for the journey ahead.</footer></body></html>;
}

