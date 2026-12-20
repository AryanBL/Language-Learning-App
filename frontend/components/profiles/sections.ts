// Fragment navigation preserves mounted exercises and their unsent answers.
export function showSection(section: "overview" | "diagnostic" | "practice" | "settings") {
  window.location.hash = section;
}

export function watchSection(update: () => void) {
  window.addEventListener("hashchange", update);
  return () => window.removeEventListener("hashchange", update);
}
