import type { Interface } from "@/lib/profiles";

export const copy = {
  workspace: ["Your learner space", "فضای یادگیری شما"],
  overview: ["Overview", "نمای کلی"],
  diagnostic: ["Diagnostic & history", "ارزیابی و تاریخچه"],
  roadmap: ["Roadmap", "نقشهٔ یادگیری"],
  practice: ["Daily practice", "تمرین روزانه"],
  settings: ["Profile settings", "تنظیمات نمایه"],
  sections: ["Learning sections", "بخش‌های یادگیری"],
  skip: ["Skip to learning content", "رفتن به محتوای یادگیری"],
  workspaceIntro: ["Review your placement and find the next step in your study plan.", "سطح پیشنهادی خود را مرور کنید و گام بعدی برنامهٔ مطالعه را پیدا کنید."],
  onboarding: ["Learning setup", "تنظیم یادگیری"],
  languageStep: ["Languages", "زبان‌ها"],
  goalsStep: ["Goals & preferences", "هدف‌ها و ترجیحات"],
  learningHelp: ["The language you’ll study and use in tasks.", "زبانی که آن را می‌آموزید و در تکلیف‌ها به کار می‌برید."],
  supportHelp: ["The language used for AI explanations and feedback.", "زبان توضیحات و بازخورد هوش مصنوعی."],
  continue: ["Continue to preferences", "ادامه به ترجیحات"],
  back: ["Back to languages", "بازگشت به زبان‌ها"],
  interface: ["Interface language", "زبان رابط کاربری"],
  nav: ["Learner controls", "کنترل‌های یادگیرنده"],
  profiles: ["Your profiles", "نمایه‌های شما"],
  active: ["Active profile", "نمایهٔ فعال"],
  add: ["Add a profile", "افزودن نمایه"],
  first: ["Set up your first profile", "ساخت نخستین نمایه"],
  choose: ["Choose what to study and the language you want explanations in.", "زبان یادگیری و زبان توضیحات را انتخاب کنید."],
  learning: ["Learning language", "زبان یادگیری"],
  support: ["Support language", "زبان توضیحات"],
  study: ["Study preferences", "ترجیحات مطالعه"],
  purpose: ["Learning purpose", "هدف یادگیری"],
  interests: ["Interests (optional)", "علاقه‌ها (اختیاری)"],
  minutes: ["Daily study time (minutes)", "زمان مطالعهٔ روزانه (دقیقه)"],
  range: ["Enter a whole number from 5 to 180.", "عددی صحیح بین ۵ و ۱۸۰ وارد کنید."],
  skills: ["Target skills", "مهارت‌های هدف"],
  priorities: ["Choose at least one skill to prioritize during practice.", "دست‌کم یک مهارت را برای تمرین انتخاب کنید."],
  corrections: ["Correction preference", "شیوهٔ اصلاح"],
  correctionHelp: [
    "Immediate: correct as you go. Selective: highlight key mistakes. End of session: review together at the end.",
    "فوری: اصلاح هنگام تمرین. گزینشی: اصلاح خطاهای مهم. پایان جلسه: مرور در پایان تمرین.",
  ],
  chooseOption: ["Choose an option", "یک گزینه انتخاب کنید"],
  save: ["Save changes", "ذخیرهٔ تغییرات"],
  create: ["Create profile", "ساخت نمایه"],
  cancel: ["Cancel", "انصراف"],
  editStudy: ["Edit study preferences", "ویرایش ترجیحات مطالعه"],
  editSupport: ["Change support language", "تغییر زبان توضیحات"],
  noPreferences: ["Set your study preferences when you’re ready.", "هر زمان آماده بودید، ترجیحات مطالعه را تنظیم کنید."],
  none: ["None selected", "انتخاب نشده"],
  saving: ["Saving…", "در حال ذخیره…"],
  saved: ["Changes saved.", "تغییرات ذخیره شد."],
  error: ["Could not save your changes. Please try again.", "ذخیره انجام نشد. دوباره تلاش کنید."],
  duplicate: ["This language already has a profile. Reload the page to open it.", "نمایهٔ این زبان وجود دارد. صفحه را دوباره بارگیری کنید."],
  invalid: ["Check the selected options and daily study time.", "گزینه‌ها و زمان مطالعه را بررسی کنید."],
  session: ["Your learner session is unavailable. Sign in again.", "نشست یادگیرنده در دسترس نیست. دوباره وارد شوید."],
  login: ["Sign in", "ورود"],
  signOut: ["Sign out", "خروج"],
  signingOut: ["Signing out…", "در حال خروج…"],
} as const;

export function strings(locale: Interface) {
  const index = locale === "fa" ? 1 : 0;
  return (key: keyof typeof copy) => copy[key][index];
}

const evidenceStatuses: Record<string, readonly [string, string]> = {
  technical_failure: ["Technical retry needed", "نیازمند تلاش دوباره"],
  conflicting_evidence: ["Conflicting evidence", "شواهد ناسازگار"],
  below_a1: ["A1 evidence not demonstrated", "شواهد سطح A1 کافی نبود"],
  insufficient_evidence: ["Insufficient evidence", "شواهد ناکافی"],
  inconclusive: ["Inconclusive", "نتیجهٔ نامشخص"],
  provisional: ["Provisional evidence", "شواهد اولیه"],
};

export function evidenceLabel(status: string, level: string | null, locale: Interface) {
  if (status === "supported" && level) return level;
  return (evidenceStatuses[status] ?? ["Incomplete evidence", "شواهد ناقص"])[locale === "fa" ? 1 : 0];
}
