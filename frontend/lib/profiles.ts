export const languages = {
  en: ["English", "انگلیسی", "Hello! How are you?"],
} as const;

export const purposes = {
  travel: ["Travel", "سفر"],
  academic: ["Academic studies", "تحصیل"],
  career: ["Professional development", "پیشرفت شغلی"],
  immigration: ["Immigration", "مهاجرت"],
  everyday: ["Everyday communication", "ارتباط روزمره"],
  personal: ["Personal interest", "علاقهٔ شخصی"],
  exam: ["Exam preparation", "آمادگی برای آزمون"],
} as const;

export const interests = {
  technology: ["Technology", "فناوری"], science: ["Science", "علم"],
  music: ["Music", "موسیقی"], film: ["Film", "سینما"],
  literature: ["Literature", "ادبیات"], sports: ["Sports", "ورزش"],
  travel: ["Travel", "سفر"], business: ["Business", "کسب‌وکار"], culture: ["Culture", "فرهنگ"],
} as const;

export const skills = {
  reading: ["Reading", "خواندن"], writing: ["Writing", "نوشتن"],
  listening: ["Listening", "شنیدن"], speaking: ["Speaking", "گفتن"],
} as const;

export const corrections = {
  immediate: ["Immediate corrections", "اصلاح فوری"],
  selective: ["Selective corrections", "اصلاح گزینشی"],
  end_of_session: ["End-of-session feedback", "بازخورد پایان جلسه"],
} as const;

export type Language = keyof typeof languages;
export type Interface = "en" | "fa";
export type Preferences = {
  purpose: keyof typeof purposes;
  interests: (keyof typeof interests)[];
  daily_minutes: number;
  target_skills: (keyof typeof skills)[];
  correction: keyof typeof corrections;
};
export type Profile = {
  id: string;
  learning_language: Language;
  support_language: Language;
  created_at: string;
  preferences: Preferences | null;
};
export type Settings = { active_profile_id: string | null; interface_language: Interface };
export type Workspace = Settings & { profiles: Profile[] };

export function options<T extends string>(values: Record<T, readonly [string, string, ...string[]]>) {
  return Object.keys(values) as T[];
}

export type ReadingFeedbackView = {
  report_status?: "pending" | "ready" | "failed" | null;
  report_error?: string | null;
  report?: {
    summary: string;
    strengths: string[];
    next_steps: string[];
    resources: { title: string; url: string; practice: string }[];
  } | null;
};
