import type { Interface, Language, ReadingFeedbackView } from "@/lib/profiles";

export type ReadingPurpose = "base" | "probe" | "challenge";
export type ReadingState =
  | "ready_to_assign"
  | "challenge_choice"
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
    expression?: { text: string };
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
  classification: string;
  supported: boolean;
  passage_totals?: number[];
  outcomes?: Record<string, number>;
  passage_bands: string[];
  passage_scores: number[];
  passage_answered?: number[];
  total_correct: number;
  competencies_sampled: string[];
  competencies_correct: string[];
  competency_groups_supported: string[][];
  competency_groups_not_supported: string[][];
};

export type PhaseEvidence = {
  purpose: ReadingPurpose;
  correct: number;
  valid: number;
  reason: "manual" | "timeout" | "abandoned";
  modules: ModuleEvidence[];
  difficulty: Record<string, Record<string, { correct: number; total: number }>>;
  fixture: boolean;
  placement: string | null;
  perfect?: boolean;
};

export type ReadingResult = {
  result_version?: number;
  weighted?: WeightedEvidence;
  base?: PhaseEvidence;
  probe?: PhaseEvidence;
  challenge?: PhaseEvidence;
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
  version: 4 | 5;
  stage: number;
  purpose?: ReadingPurpose;
  state: ReadingState;
  base_placement?: string | null;
  offer_expires_at?: string;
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
