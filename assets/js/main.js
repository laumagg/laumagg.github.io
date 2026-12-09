// Entry point: starts every behaviour. Each module checks whether its
// elements exist on the current page, so all of them are safe to run everywhere.
import { initNavMenu } from "./nav-menu.js";
import { initHeaderAutohide } from "./header-autohide.js";
import { initRevealOnScroll } from "./reveal-on-scroll.js";
import { initExternalLinks } from "./external-links.js";
import { initBackToTop } from "./back-to-top.js";

initNavMenu();
initHeaderAutohide();
initRevealOnScroll();
initExternalLinks();
initBackToTop();
