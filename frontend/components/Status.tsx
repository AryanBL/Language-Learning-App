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

export function Skeleton({ label }: { label: string }) {
  return <div className="loading-state" role="status">
    <span className="skeleton-line" aria-hidden="true" />
    <span>{label}</span>
  </div>;
}
