# Architecture

How lauraamaro.eu is built. Start here before changing anything.
Status: **Phase 2 of the redesign** (design system, layouts and components in place; content still partly placeholders, see CONTENT_TODO.md).

## Build and deploy

- Jekyll site, built by **GitHub Pages** from the `gh-pages` branch (classic build, no Actions). No theme: every layout and style is in this repo.
- `Gemfile` pins `github-pages ~> 232`, the same Jekyll (3.10) that GitHub Pages runs.
- Local preview: `bundle exec jekyll serve`, then open http://localhost:4000.
- Jekyll 3 rules to keep in mind:
  - Sass is libsass: `@import` only, no `@use`/`@forward`. Sass's own `min()`/`max()` can't mix units, so values like `min(100%, 18rem)` live in CSS custom properties in `_tokens.scss`.
  - In `_config.yml`, `exclude:` *replaces* Jekyll's defaults, so the defaults are listed there too. Add new non-site files (notes, tooling) to that list.

## Folder structure

```
_config.yml            Site settings, default language, exclude list
_data/
  i18n/en.yml          UI strings (labels, buttons), English
  navigation.yml       Main navigation (Work, Art, Lab, About, Contact)
  social-media.yml     LinkedIn (contact page)
  bio.yml              About: bio paragraphs and photo
  experience.yml       About: work branch of the history graph
  education.yml        About: education branch of the history graph
  stack.yml            About: tech stack groups
_layouts/              Page templates (see below)
_includes/             Reusable HTML pieces, one per component
_sass/
  base/                tokens, fonts, reset, typography, utilities, motion
  layout/              header, footer
  components/          one file per component, named like its include
  pages/               small page-specific rules (home, project, about, index, 404)
assets/
  css/main.scss        The only stylesheet: imports the _sass partials
  js/main.js           The only script tag: imports one module per behaviour
  fonts/               Self-hosted fonts (see "Fonts")
  favicon/             Favicons
pages/                 Project pages, the Work/Lab/Art index pages, About, Contact
uploads/               Images: headers/ (hero images), cuts/ (card thumbnails), one folder per project gallery
scripts/               optimize-images.py: shrinks oversized images (not published)
main.markdown          Home page
404.md                 Not-found page
```

## Layouts

```
base                   <head>, header, footer, scripts: the only place they exist
├── home               main.markdown: tagline, subtitle, word menu (huge links to every page)
├── index              pages/work|lab|art.markdown: title + intro left, huge project names right
├── contact            pages/contact.markdown: invitation, LinkedIn, contact form
├── project            every project page (work, lab, art)
└── about              pages/about.markdown: bio, experience, education, stack
404.md uses base directly.
```

## Includes

Each include starts with a comment block describing its parameters and usage.

| Include | Parameters | Used in |
|---|---|---|
| `site-header.html` | – | base |
| `site-footer.html` | – | base |
| `logo.html` | – | site-header. Inline SVG of the favicon shape, coloured by CSS (`currentColor`) |
| `page-url.html` | `ref`, `lang` (optional); sets `page_url` | header, home, anywhere a page is linked by ref |
| `social-links.html` | `modifier` (optional) | contact |
| `project-hero.html` | – | project. **PROTECTED** |
| `detail-block.html` | – | project; includes `detail-block-<category>.html` |
| `detail-block-work.html`, `-lab.html`, `-art.html` | – | detail-block: the rows of each category |
| `detail-row.html` | `label`, `value`, `wide` (optional) | detail-block variants |
| `detail-team.html` | – | detail-block variants |
| `detail-tech.html` | – | detail-block variants |
| `people-list.html` | `people` | detail-team |
| `tag-list.html` | `tags`, `primary_label` (optional) | detail-tech, stack-groups |
| `project-video.html` | – | project |
| `project-publication.html` | – | project |
| `gallery.html` | `folder`, `orientation` (optional) | project |
| `contact-form.html` | – | contact |
| `git-graph.html` | none | about: lab pages (`category: lab`, by `year`), education (`education.yml`) and work (`experience.yml`) as one `git log --graph`-style history. Lab and work fork off education; education merges into work when it ends. Art projects are left out (they belong to the jobs listed), and so are theses (lab pages an education entry links to). New entries appear automatically |
| `stack-groups.html` | `groups` | about |

## Styles

- **Tokens:** every colour, font, size, space, radius and timing is a CSS custom property in `_sass/base/_tokens.scss`. No other file may use a raw colour or a magic number (exception: the protected hero). Breakpoints are Sass variables (`$bp-sm`, `$bp-md`, `$bp-lg`) because custom properties can't be used in media queries.
- **Light mode only.** A dark mode can be added later by overriding the colour tokens in one block.
- **Naming:** BEM classes that match the include and partial: `detail-block.html` ↔ `_detail-block.scss` ↔ `.detail-block__label`, `.detail-block__row--wide`.
- **Colours:** set in four lines at the top of `_sass/base/_tokens.scss` (`--color-primary`, `--color-secondary`, `--color-off-white`, `--color-black`); every other colour token refers to them. Two colours only: a dark primary (`--color-accent`, `--color-accent-strong`: titles, links, rules, buttons, secondary text) and a light secondary (`--color-accent-soft`, `--color-surface`: tinted sections such as the contact block, hovers, main tags), plus off-white (background, button labels, form fields) and black (headings and body text). No greys. Black is never used as an accent or hover colour. Text colours must keep 4.5:1 contrast on their background.
- **Page themes:** `_layouts/base.html` puts a theme class on `<body>` by layout: `theme--primary` (primary background; headings, menu and labels in the secondary colour, running text off-white; Home, Work, Lab, Art) or `theme--secondary` (secondary background; About, project pages, Contact, 404). The theme blocks at the end of `_tokens.scss` only swap colour roles, and the header and footer use `--color-bg`, so they always match the page. Hovered rows use `--color-hover-bg` / `--color-hover-text`. Form fields and highlighted tags are always off-white.
- **Motion** (`_sass/base/_motion.scss`, all off with reduced motion): pages change with a bottom-to-top wipe (cross-document View Transitions, `--duration-page`; browsers without support just change page). The opt-in `@view-transition` rule must stay inline in the `<head>` of `_layouts/base.html`: when it is only in the stylesheet, Chrome often skips the transition; menu rows on Home/Work/Lab/Art fill with the hover colour from bottom to top (`fill-from-bottom` mixin); elements blur in as they scroll into view.
- **Buttons:** one style for every button (`.button`): filled with the primary; on hover the background behind shows through, with a primary outline and text.
- **Shape language:** taken from Bruno Ace, whose letters are rounded rectangles. Every corner uses `--radius` (7px): buttons, tags, form fields, images, cards, videos, panels. No pill shapes. Exception: the full-width project hero image stays square (protected, and it touches the screen edges).
- **Tags:** highlighted tags are off-white with a primary outline; the others have no fill (secondary outline, off-white on secondary sections).
- **Asides** like the image credits and the 404 joke (`// …`) are small italic body text in the primary colour. No monospace font.
- **Look:** a "technical drawing" style, from La Playa and Lauren Waller references Laura liked:
  - No divider lines anywhere (Laura): header, footer, sections, the detail block, the history graph's text and the lists are separated by space and background colour only.
  - Big Bruno Ace titles (`h1` uses `--step-6`, `h2` `--step-4`) against small uppercase labels (`--tracking-caps`). `--step-6` has a 2.25rem floor so the longest words (~6.9em wide) fit a 320px phone.
  - `.section--surface`: secondary-colour section, used for the contact page and the About tech stack.

### Fonts

Self-hosted in `assets/fonts/` (Latin subset), so no request goes to Google. Both are under the SIL Open Font License. Same pairing as the old site.
- **Bruno Ace:** h1, h2 and the 404 number, in the main accent colour (`--font-display`)
- **Hind Vadodara:** body text in light (300), plus h3/h4 and small titles in medium (`--font-body`). One file per weight: 300, 400, 500, 600

## Scripts

Vanilla ES modules, no framework. `assets/js/main.js` imports and starts each one; each module checks whether its elements are on the page.

| Module | Does |
|---|---|
| `nav-menu.js` | Mobile hamburger menu: open/close, Escape, closes after following a link |
| `header-autohide.js` | **PROTECTED behaviour**: hides the header on project pages while the title block is out of view |
| `reveal-on-scroll.js` | Blur-in (fade, rise, sharpen) of `.animate-on-view` elements: section titles, project names, blocks; off with reduced motion |
| `external-links.js` | Links to other websites open in a new tab (`target="_blank"`, `rel="noopener noreferrer"`) with a hidden "(opens in a new tab)" for screen readers, from `links.new_tab` in the i18n files |
| `back-to-top.js` | Hides the footer's "Back to top" link while the page fits on screen (re-checked on resize) |

## Content model

### Project front matter

Every project page in `pages/` has these fields. `pages/template.markdown` (unpublished) shows all of them with example values; copy it to start a new page.

| Field | Meaning |
|---|---|
| `layout`, `permalink` | always `project`, and `/projects/<slug>/` |
| `lang` | always `en` (the site is English only) |
| `ref` | the page's id, e.g. `ikrd`; links between pages and the About history use it |
| `category` | `work`, `lab` or `art`: decides the index page and detail-block variant |
| `order` | position on the index page; lower comes first. Steps of 10 leave room for new pages |
| `flagship` | `true` to list the project first on its Work/Lab/Art page; leave it out otherwise |
| `card.image` | not shown anywhere at the moment (it was the card image); kept so lists can show images again later |
| `card.orientation` | optional, `vertical` for portrait thumbnails |
| `card.title` | optional shorter or different name for the project lists; defaults to `title` |
| `card.role-tag` | optional role label shown next to the year in the project lists |
| `title`, `subtitle`, `description` | page heading; `description` is the one-line intro under it, and also the page's description for search engines and link previews |
| `image` | image of the protected hero (see below), also used as the link-preview image |
| `year`, `event`, `location`, `platform`, `tech`, `team` | existing details |
| `detail.*` | extra detail-block values, see below |
| `gallery-media-path` | folder whose images make the gallery |
| `gallery-orientation` | optional, `vertical` for portrait gallery images |
| `gallery-alt` | optional alt text per gallery image: file name without extension → text (quote names that look like numbers). Images without an entry use the file name |
| `video`, `publication` | optional |

**Detail block.** Shown at the top of each project page. Which `detail.*` keys exist depends on the category:

| Category | Shown | New keys in `detail:` |
|---|---|---|
| work | year · organisation · my role · team size · platform/stack | `my-role`, `organisation`, `team-size` |
| lab | year · event · my role · team · stack · result | `my-role`, `result` |
| art | year · venue (`event`) · medium (`platform`, `tech`) · my role · collaborators (`team`) | `my-role` |

`detail.*` values are only filled in once Laura has approved them (see `content-proposals/`). Empty keys are not shown.

Other pages have `lang` and `ref` too:
- **Home** (`main.markdown`): `hero.tagline` (the title) and `hero.positioning` (the subtitle). The word menu follows `_data/navigation.yml`.
- **Contact** (`pages/contact.markdown`): `intro` = the short invitation next to the form.
- **Index pages** (`pages/work.markdown` etc.): `title` and `project_category` (which projects to list). Optional Markdown body = intro text.
- **About** (`pages/about.markdown`): only `title`; everything else comes from `_data/`.

### Data files

Lists on the About page come from `_data/` and are rendered with loops. Text fields sit under the language code, which is what the layouts read:

```yaml
location:
  en: Berlin, Germany
```

- `experience.yml` and `education.yml`: newest first, dates as `"YYYY-MM"`, empty `end` = current. `related_projects` / `related_project` use page `ref`s.
- `stack.yml`: groups, each with `tools`; `primary: true` marks core tools.
- `bio.yml`: one list item per paragraph.

## How UI strings work

- The site is **English only** (Laura, 2026-12-09; the Spanish version was dropped).
- UI text is never written into layouts. It is read from `site.data.i18n[page.lang]`, e.g. `{{ site.data.i18n[page.lang].nav.about }}`, so all labels live in one file, `_data/i18n/en.yml`.
- Each page sets `lang: en` and a `ref`. `page-url.html` finds a page's URL by its `ref`, so links don't break when a permalink changes.
- `_config.yml` sets `default_lang: en` and `locale: en_US` for Open Graph.

## SEO

- `jekyll-seo-tag` writes the `<title>`, description, canonical URL and Open Graph/Twitter tags from each page's front matter; `jekyll-sitemap` builds `sitemap.xml` and `robots.txt`. Both are on GitHub Pages' plugin list.
- `url` in `_config.yml` is the real domain (`https://lauraamaro.eu`), so canonical links and preview images point there.
- **Description:** each page's `description`. Pages without one use `description` in `_config.yml` (the home positioning line).
- **Preview image:** each project page's `image` (its hero). Every other page uses `/assets/images/og-default.png` (1200×630: logo, name, positioning line), set in `_config.yml` → `defaults`.

### Add a UI string

1. Add the key to `_data/i18n/en.yml` under the right group.
2. Use it in the layout or include: `{{ site.data.i18n[page.lang].<group>.<key> }}`.

### Add a project page

1. Copy `pages/template.markdown` to `pages/<slug>.markdown` and remove `published: false`.
2. Set `permalink: /projects/<slug>/`, `ref: <slug>`, `category`, `order` and the card image. Add `flagship: true` only if it should be listed first on its Work/Lab/Art page.
3. Put the header image in `uploads/headers/`, the thumbnail in `uploads/cuts/`, and gallery images in `uploads/<slug>/`.
4. Write the page text below the front matter.
5. Run `python scripts/optimize-images.py` to see which new images are too big, then `python scripts/optimize-images.py --apply` to shrink them (needs ffmpeg). Heroes end up at most 2560 px wide, other images at most 1920 px; PNGs without transparency become JPEGs and the references in `pages/` are updated.

## PROTECTED: the project hero

`<div id="project-hero">` on project pages must look and behave exactly as on the old site (full details in `AUDIT.md` section 3). Where it lives:

- **Markup:** `_includes/project-hero.html`. The image comes from each page's `image` (called `header-image` until 2026-12-09; renamed so jekyll-seo-tag uses it too, output unchanged). Its inline `style="background-image: …"` is the one allowed inline style.
- **CSS:** `_sass/components/_project-hero.scss`, copied verbatim from the old site, including the parallax (`background-attachment: fixed`) and the override at ≤1400px. Its raw numbers are the one exception to the tokens rule.
- **Placement:** in `_layouts/project.html`, directly after `#project-title-wrapper` and outside `.container`, so it stays full width.
- **Related behaviour, also kept:** `assets/js/header-autohide.js` hides the header while `#project-title-wrapper` is less than 15% visible. Don't rename that id.
