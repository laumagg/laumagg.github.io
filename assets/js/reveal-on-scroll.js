// Fades elements with .animate-on-view in as they scroll into view, once.
// Only elements that start off screen are hidden (.is-pending), so nothing
// already visible flickers. Skipped entirely when the visitor prefers
// reduced motion.

const VISIBLE_THRESHOLD = 0.15;

export function initRevealOnScroll() {
  const elements = document.querySelectorAll(".animate-on-view");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (elements.length === 0 || reducedMotion || !("IntersectionObserver" in window)) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.remove("is-pending");
          observer.unobserve(entry.target);
        } else {
          entry.target.classList.add("is-pending");
        }
      });
    },
    { threshold: VISIBLE_THRESHOLD }
  );
  elements.forEach((element) => observer.observe(element));
}
