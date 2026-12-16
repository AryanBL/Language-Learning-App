import { CircleAlert, CircleCheck } from "lucide-react";
import type { ReactNode } from "react";

export function Notice({ children, tone = "info" }: {
  children: ReactNode;
  tone?: "info" | "error" | "success";
}) {
  const Icon = tone === "success" ? CircleCheck : CircleAlert;
  return <div className={`notice ${tone}`} role={tone === "error" ? "alert" : "status"}>
    <Icon size={19} aria-hidden="true" />
    <div>{children}</div>
  </div>;
}

type StudyMode = "review" | "audio" | "plan" | "prepare";

export function StudyMark({ mode = "review" }: { mode?: StudyMode }) {
  return <span aria-hidden="true" className={`study-mark ${mode}`}>
    <i/><i/><i/><i/><i/>
  </span>;
}

export function Skeleton({ label, mode = "prepare" }: { label: string; mode?: StudyMode }) {
  return <div className="loading-state" role="status">
    <StudyMark mode={mode}/>
    <span>{label}</span>
  </div>;
}
