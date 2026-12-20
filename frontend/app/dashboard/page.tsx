import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import Link from "next/link";
import LearnerWorkspace from "@/components/profiles/LearnerWorkspace";
import { ApiError } from "@/lib/api";
import { serverApi } from "@/lib/server-api";
import type { Workspace } from "@/lib/profiles";
import "./workspace.css";
import "./study-split.css";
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
  let workspace: Workspace;
  try {
    workspace = await serverApi<Workspace>("/api/profiles", {
      headers: { Cookie: `session=${token}` },
      signal: AbortSignal.timeout(8000),
    });
  } catch (error) {
    if (error instanceof ApiError && [401, 403].includes(error.status)) redirect("/login");
    return <WorkspaceUnavailable />;
  }
  if (!Array.isArray(workspace.profiles)) return <WorkspaceUnavailable />;
  return <LearnerWorkspace initial={workspace} />;
}

