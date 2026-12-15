// The Auto / Light / Dark switch. Auto follows macOS; a choice is kept in localStorage and applied before the
// stylesheet loads by the one-line script in each page's <head>, so the page never flashes the other theme.
(() => {
  const root = document.documentElement;
  const buttons = document.querySelectorAll("[data-theme-choice]");
  const show = (choice) => buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.themeChoice === choice)));
  let current = "auto";
  try { current = localStorage.getItem("cam-theme") || "auto"; } catch {}
  show(current);
  buttons.forEach((button) => button.addEventListener("click", () => {
    const choice = button.dataset.themeChoice;
    if (choice === "auto") delete root.dataset.theme; else root.dataset.theme = choice;
    try { choice === "auto" ? localStorage.removeItem("cam-theme") : localStorage.setItem("cam-theme", choice); } catch {}
    show(choice);
  }));
})();
