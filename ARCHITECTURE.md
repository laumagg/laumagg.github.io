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
_config.yml            Site settings, languages, exclude list
_data/
  i18n/en.yml          UI strings (labels, buttons), English
  i18n/es.yml          Same keys, Spanish
  navigation.yml       Main navigation and the Projects submenu
  social-media.yml     LinkedIn and GitHub (footer and contact section)
  bio.yml              About: bio paragraphs and photo
  experience.yml       About: experience timeline
  education.yml        About: education block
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
pages/                 Project pages, the Work/Lab/Art index pages, About
uploads/               Images: headers/ (hero images), cuts/ (card thumbnails), one folder per project gallery
main.markdown          Home page
404.md                 Not-found page
```

## Layouts

```
base                   <head>, header, footer, scripts: the only place they exist
├── home               main.markdown: hero, selected work, how I work, contact
├── index              pages/work|lab|art.markdown: card grid of one category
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
| `hreflang.html` | – | base (`<head>`) |
| `lang-switch.html` | – | site-header |
| `page-url.html` | `ref`, `lang` (optional); sets `page_url` | header, home, anywhere a page is linked by ref |
| `social-links.html` | `modifier` (optional) | footer, contact-section |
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
| `project-pager.html` | – | project |
| `project-card.html` | `project`, `size` (`large`/`small`) | project-grid |
| `project-grid.html` | `projects`, `size` | home, index |
| `pillars.html` | `items` | home |
| `contact-section.html` | `intro` (optional) | home |
| `contact-form.html` | – | contact-section |
| `timeline-item.html` | `title`, `org`, `location`, `start`, `end`, `lines`, `related` | about (experience and education) |
| `stack-groups.html` | `groups` | about |

## Styles

- **Tokens:** every colour, font, size, space, radius and timing is a CSS custom property in `_sass/base/_tokens.scss`. No other file may use a raw colour or a magic number (exception: the protected hero). Breakpoints are Sass variables (`$bp-sm`, `$bp-md`, `$bp-lg`) because custom properties can't be used in media queries.
- **Light mode only.** A dark mode can be added later by overriding the colour tokens in one block.
- **Naming:** BEM classes that match the include and partial: `project-card.html` ↔ `_project-card.scss` ↔ `.project-card__title`, `.project-card--large`.
- **Change the accent colour:** edit `--color-accent`, `--color-accent-strong` and `--color-accent-soft` in `_tokens.scss`. The options are in `content-proposals/accent-colours.html`. Text colours must keep 4.5:1 contrast on `--color-bg`.

### Fonts

Self-hosted in `assets/fonts/` (Latin subset, enough for English and Spanish), so no request goes to Google. All three are under the SIL Open Font License.
- **Fraunces:** headings (`--font-display`)
- **Instrument Sans:** body text (`--font-body`)
- **Bruno Ace:** the old site's heading font, now only for the "Laura Amaro" wordmark (`--font-wordmark`)

## Scripts

Vanilla ES modules, no framework. `assets/js/main.js` imports and starts each one; each module checks whether its elements are on the page.

| Module | Does |
|---|---|
| `nav-menu.js` | Mobile hamburger menu: open/close, Escape, closes after following a link |
| `nav-submenu.js` | Projects submenu: click/tap/keyboard, Escape, closes on click outside or focus leaving. Hover on desktop is CSS only |
| `header-autohide.js` | **PROTECTED behaviour**: hides the header on project pages while the title block is out of view |
| `reveal-on-scroll.js` | Fade-in of `.animate-on-view` elements; off with reduced motion |

## Content model

### Project front matter

Every project page in `pages/` has these fields. `pages/template.markdown` (unpublished) shows all of them with example values; copy it to start a new page.

| Field | Meaning |
|---|---|
| `layout`, `permalink` | always `project`, and `/projects/<slug>/` |
| `lang` | `en` or `es` |
| `ref` | id shared by the EN and ES version of the same page, e.g. `ikrd` |
| `category` | `work`, `lab` or `art`: decides the index page and detail-block variant |
| `order` | position on the index page and in previous/next links; lower comes first. Steps of 10 leave room for new pages |
| `flagship` | `true` for the 4 projects on the home page; leave it out otherwise |
| `card.image` | thumbnail for cards on index pages and home |
| `card.orientation` | optional, `vertical` for portrait thumbnails |
| `card.outcome`, `card.role-tag` | flagships only: one-line outcome and role label on the home cards |
| `title`, `subtitle`, `intro` | page heading; `intro` is also the card's one-line description |
| `header-image` | image of the protected hero (see below) |
| `year`, `event`, `location`, `platform`, `tech`, `team` | existing details |
| `detail.*` | extra detail-block values, see below |
| `gallery-media-path` | folder whose images make the gallery |
| `gallery-orientation` | optional, `vertical` for portrait gallery images |
| `video`, `publication` | optional |

**Detail block.** Shown at the top of each project page. Which `detail.*` keys exist depends on the category:

| Category | Shown | New keys in `detail:` |
|---|---|---|
| work | year · organisation · my role · team size · platform/stack | `my-role`, `organisation`, `team-size` |
| lab | year · event · my role · team · stack · result | `my-role`, `result` |
| art | year · venue (`event`) · medium (`platform`, `tech`) · my role · collaborators (`team`) | `my-role` |

`detail.*` values are only filled in once Laura has approved them (see `content-proposals/`). Empty keys are not shown.

Other pages have `lang` and `ref` too:
- **Home** (`main.markdown`): its texts are in the front matter: `hero` (tagline, positioning, photo, photo_alt), `pillars` (title, text) and `contact_intro`.
- **Index pages** (`pages/work.markdown` etc.): `title` and `project_category` (which projects to list). Optional Markdown body = intro text.
- **About** (`pages/about.markdown`): only `title`; everything else comes from `_data/`.

### Data files

Lists on the About page come from `_data/` and are rendered with loops. Text that changes per language is written as:

```yaml
location:
  en: Berlin, Germany
  es: Berlín, Alemania
```

- `experience.yml` and `education.yml`: newest first, dates as `"YYYY-MM"`, empty `end` = current. `related_projects` / `related_project` use page `ref`s.
- `stack.yml`: groups, each with `tools`; `primary: true` marks core tools.
- `bio.yml`: one list item per paragraph.

## How i18n works

- **Approach:** no plugin (GitHub Pages doesn't allow `jekyll-polyglot`). English pages live at their normal URLs, Spanish pages under `/es/`.
- Each page sets `lang` and `ref`. The EN and ES versions of a page share the same `ref`; the language switcher and `hreflang` links find the other version with `site.pages | where: "ref", page.ref` (`lang-switch.html`, `hreflang.html`). The switcher stays hidden until a Spanish page exists.
- `_config.yml` lists `languages` and `default_lang`, and sets `locale: en_US` for Open Graph. Spanish pages set `locale: es_ES`. *(Phase 4)*
- UI text is never written into layouts. It is read from `site.data.i18n[page.lang]`, e.g. `{{ site.data.i18n[page.lang].nav.about }}`.

### Add a UI string

1. Add the key to `_data/i18n/en.yml` under the right group.
2. Add the same key to `_data/i18n/es.yml`. Both files must always have the same keys.
3. Use it in the layout or include: `{{ site.data.i18n[page.lang].<group>.<key> }}`.

### Add a project page

1. Copy `pages/template.markdown` to `pages/<slug>.markdown` and remove `published: false`.
2. Set `permalink: /projects/<slug>/`, `ref: <slug>`, `category`, `order` and the card image. Add `flagship: true` only if it belongs on the home page.
3. Put the header image in `uploads/headers/`, the thumbnail in `uploads/cuts/`, and gallery images in `uploads/<slug>/`.
4. Write the page text below the front matter.
5. *(Phase 4)* Add the Spanish version under `/es/projects/<slug>/` with the same `ref`.

## PROTECTED: the project hero

`<div id="project-hero">` on project pages must look and behave exactly as on the old site (full details in `AUDIT.md` section 3). Where it lives:

- **Markup:** `_includes/project-hero.html`. The image comes from each page's `header-image`. Its inline `style="background-image: …"` is the one allowed inline style.
- **CSS:** `_sass/components/_project-hero.scss`, copied verbatim from the old site, including the parallax (`background-attachment: fixed`) and the override at ≤1400px. Its raw numbers are the one exception to the tokens rule.
- **Placement:** in `_layouts/project.html`, directly after `#project-title-wrapper` and outside `.container`, so it stays full width.
- **Related behaviour, also kept:** `assets/js/header-autohide.js` hides the header while `#project-title-wrapper` is less than 15% visible. Don't rename that id.
