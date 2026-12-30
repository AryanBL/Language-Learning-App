import type { Interface, Language, ReadingFeedbackView } from "@/lib/profiles";

export type ReadingPurpose = "base";
export type ReadingState =
  | "ready_to_assign"
  | "ready_to_start"
  | "evaluating"
  | "in_progress"
  | "technically_missing"
  | "configuration_unavailable"
  | "complete"
  | "archived";

export type ReadingOption = { id: string; text: string };

export type ReadingUnit = {
  id: string;
  passage_id: string;
  task_id?: string;
  family: string;
  difficulty?: "FOUNDATION" | "CORE" | "STRETCH";
  prompt: string;
  response: {
    options?: ReadingOption[];
    group_id?: string;
    paragraph_id?: string;
    max_words?: number;
    expression?: { paragraph_id: string; start: number; end: number; text: string };
  };
};

export type ReadingSessionModule = {
  language: Language;
  passages: {
    id: string;
    target_band?: string;
    title: string | null;
    paragraphs: { id: string; text: string }[];
  }[];
  scoring_units: ReadingUnit[];
  groups: {
    id: string;
    passage_id?: string;
    instructions?: string | null;
    headers?: string[];
    options: ReadingOption[];
    reuse_headings: boolean;
  }[];
};

export type ModuleEvidence = {
  stage: number;
  band: string | null;
  passage_totals?: number[];
  outcomes?: Record<string, number>;
  passage_bands: string[];
  passage_scores: number[];
  passage_answered?: number[];
  total_correct: number;
  competencies_sampled: string[];
  competencies_correct: string[];
  competencies_assessed: string[];
  competencies_unassessed: string[];
};

export type ReadingResult = {
  result_version: 3;
  weighted: WeightedEvidence;
  label?: string;
  status: "supported" | "below_a1" | "inconclusive";
  level: string | null;
  modules: ModuleEvidence[];
  reasons: string[];
  limitation: string;
  fixture: boolean;
};

export type WeightedEvidence = {
  correct: number;
  valid: number;
  reason: "manual" | "timeout";
  points: number;
  max_points: number;
  difficulty: Record<string, { correct: number; total: number; weight: number }>;
  placement: string;
};

export type ReadingViewV4 = ReadingFeedbackView & {
  version: 5;
  stage: number;
  purpose?: ReadingPurpose;
  state: ReadingState;
  waiting_for_content?: boolean;
  submission_reason?: string;
  completed_units: number;
  max_units: number;
  passage_count?: number;
  question_count?: number;
  duration_seconds?: number;
  started_at?: string;
  deadline_at?: string;
  server_now?: string;
  delivery_id: string | null;
  revision?: number;
  responses?: Record<string, string>;
  flagged_unit_ids?: string[];
  module: ReadingSessionModule | null;
  result: ReadingResult | null;
};

export type Copy = (english: string, persian: string) => string;

export function copy(locale: Interface): Copy {
  return (english, persian) => (locale === "fa" ? persian : english);
}

export function formatDuration(seconds: number | undefined, locale: Interface) {
  const minutes = (seconds ?? 0) / 60;
  return new Intl.NumberFormat(locale === "fa" ? "fa-IR" : "en", {
    maximumFractionDigits: 1,
  }).format(minutes);
}
