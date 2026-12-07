// Opens every link to another website in a new tab (Laura's choice).
// rel="noopener" stops the new page from controlling this one. Screen
// reader users hear "(opens in a new tab)" from a hidden label, translated
// via the data-new-tab-label attribute on <body>.

export function initExternalLinks() {
  const label = document.body.dataset.newTabLabel;

  document.querySelectorAll("a[href]").forEach((link) => {
    const url = new URL(link.href, window.location.href);
    const isWebLink = url.protocol === "http:" || url.protocol === "https:";
    if (!isWebLink || url.host === window.location.host) return;

    link.target = "_blank";
    link.relList.add("noopener", "noreferrer");

    if (label && !link.querySelector(".visually-hidden")) {
      const hint = document.createElement("span");
      hint.className = "visually-hidden";
      hint.textContent = ` (${label})`;
      link.append(hint);
    }
  });
}
