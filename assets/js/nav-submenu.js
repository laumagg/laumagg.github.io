// "Projects" submenu: opens on click, tap or keyboard (hover on desktop is
// pure CSS). Closes on Escape, on a click outside, or when focus leaves it.

export function initNavSubmenu() {
  document.querySelectorAll(".site-nav__item--submenu").forEach((item) => {
    const toggle = item.querySelector(".site-nav__toggle");
    if (!toggle) return;

    const setOpen = (open) => toggle.setAttribute("aria-expanded", String(open));

    toggle.addEventListener("click", () => {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    item.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });

    item.addEventListener("focusout", (event) => {
      if (!item.contains(event.relatedTarget)) setOpen(false);
    });

    document.addEventListener("click", (event) => {
      if (!item.contains(event.target)) setOpen(false);
    });
  });
}
