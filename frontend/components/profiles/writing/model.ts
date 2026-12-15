import type { Language } from "@/lib/profiles";

export type Local = (english: string, persian: string) => string;

export type Task = {
  id: string;
  ordinal: number;
  title: string;
  scenario: string;
  audience: string;
  purpose: string;
  instructions: string[];
  materials: { id: string; label: string; content: string }[];
  response_length_guidance: { min_words: number; max_words: number };
};

export type Draft = { original: string; revision: number; saved_at: string | null };
export type Submitted = { id: string; original: string | null; skipped: boolean; submitted_at: string };

export type Report = {
  status: "supported" | "provisional" | "inconclusive" | "below_a1";
  level: string | null;
  reason: string;
  fixture: boolean;
  findings: {
    kind: "strength" | "priority";
    competency: string;
    text: string;
    exercise: string | null;
    examples: string[];
  }[];
  competencies: Record<string, string>;
  dimensions: Record<string, string>;
  samples: { ordinal: number; title: string; original: string | null; skipped: boolean }[];
};

export type Attempt = {
  id: string;
  state: "awaiting_task" | "draft" | "queued" | "evaluating" | "evaluation_failed" | "complete";
  language: Language;
  support_language: Language;
  current: Task | null;
  draft: Draft | null;
  submission: Submitted | null;
  completed_tasks: number;
  preparing_task: boolean;
  retry_available: boolean;
  phase: "primary" | "additional_review" | "report" | null;
  error: "bank_unavailable" | "configuration_unavailable" | "evaluation_unavailable" | null;
  report: Report | null;
  archived: boolean;
};

export type Availability = {
  enabled: boolean;
  latest: string | null;
  history: { id: string; created_at: string; complete: boolean; archived: boolean }[];
};

export const pathFor = (id: string) => `/api/writing-v2/${id}`;
export const post = (body: object = {}) => ({ method: "POST", body: JSON.stringify(body) });
