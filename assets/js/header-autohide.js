// PROTECTED behaviour (AUDIT.md section 3, Laura's answer 7): on project pages
// the header hides while the project title block is less than 15% visible,
// so the hero image is seen without the header. Same trigger and threshold
// as the old site. On other pages the header always stays visible.

const VISIBLE_THRESHOLD = 0.15;

export function initHeaderAutohide() {
  const header = document.getElementById("site-header");
  const title = document.getElementById("project-title-wrapper");
  if (!header || !title || !("IntersectionObserver" in window)) return;

  const observer = new IntersectionObserver(
    ([entry]) => header.classList.toggle("is-hidden", !entry.isIntersecting),
    { threshold: VISIBLE_THRESHOLD }
  );
  observer.observe(title);
}
