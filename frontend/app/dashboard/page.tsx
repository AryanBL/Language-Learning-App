import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import Link from "next/link";
import LearnerWorkspace from "@/components/profiles/LearnerWorkspace";
import { API } from "@/lib/api";
import type { Workspace } from "@/lib/profiles";
import "./workspace.css";
import "@/components/profiles/writing/writing.css";

function WorkspaceUnavailable() {
  return <main className="center-card">
    <h1>Could not load your profiles</h1>
    <p>Check your connection and try loading your learner space again.</p>
    <Link className="button" href="/dashboard">Try again</Link>
  </main>;
}

export default async function Dashboard() {
  const token = (await cookies()).get("session")?.value;
  if (!token) redirect("/login");
  let response: Response;
  try {
    response = await fetch(`${API}/api/profiles`, {
      headers: { Cookie: `session=${token}` },
      cache: "no-store",
      signal: AbortSignal.timeout(8000),
    });
  } catch {
    return <WorkspaceUnavailable />;
  }
  if (response.status === 401 || response.status === 403) redirect("/login");
  if (!response.ok) return <WorkspaceUnavailable />;
  const workspace: Workspace = await response.json();
  return <LearnerWorkspace initial={workspace} />;
}

