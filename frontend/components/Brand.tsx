import Link from "next/link";

export default function Brand({ href = "/" }: { href?: string }) {
  return <Link className="brand" href={href} lang="en" dir="ltr">
    <svg className="brand-mark" viewBox="0 0 34 32" width="34" height="32" fill="currentColor" aria-hidden="true">
      <path d="M1 7c7-2 12 0 15 3v18c-4-4-9-5-15-3zM18 10c3-3 8-5 15-3v18c-6-2-11-1-15 3z"/>
      <path d="M18 7c1-3 4-6 10-7v4c-4 0-7 1-10 3z"/>
    </svg>
    Lingo Current
  </Link>;
}
