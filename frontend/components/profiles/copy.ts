import type { Interface } from "@/lib/profiles";

export const copy = {
  workspace: ["Your learner space", "فضای یادگیری شما"],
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
  sample: ["Sample phrase", "عبارت نمونه"],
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
