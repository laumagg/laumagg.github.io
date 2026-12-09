// Hides the footer's "Back to top" link when the page fits on screen, since
// there is nothing to scroll back to. Re-checks whenever the page or the
// window changes size (resizing, images loading). Without JS the link stays.

export function initBackToTop() {
  const link = document.querySelector(".site-footer__top");
  if (!link || !("ResizeObserver" in window)) return;

  const root = document.documentElement;
  const update = () => {
    link.hidden = root.scrollHeight <= root.clientHeight;
  };

  // body changes size with the content; html with the window.
  const observer = new ResizeObserver(update);
  observer.observe(document.body);
  observer.observe(root);
}
