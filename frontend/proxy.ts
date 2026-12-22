import { NextResponse, type NextRequest } from "next/server";

function apiOrigin() {
  return (
    process.env.INTERNAL_API_URL?.trim() ||
    process.env.NEXT_PUBLIC_API_URL?.trim() ||
    "http://localhost:8000"
  ).replace(/\/+$/, "");
}

export function proxy(request: NextRequest) {
  const { pathname, search } = request.nextUrl;
  return NextResponse.rewrite(new URL(`${pathname}${search}`, apiOrigin()));
}

export const config = {
  matcher: ["/api/:path*", "/health", "/health/:path*"],
};
