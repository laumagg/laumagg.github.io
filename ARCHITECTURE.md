# Architecture

How lauraamaro.eu is built. Start here before changing anything.
Status: **Phase 1 of the redesign** (content model and i18n in place; layouts not rebuilt yet).
Sections marked *(Phase 2)* describe parts that don't exist yet.

## Build and deploy

- Jekyll site, built by **GitHub Pages** from the `gh-pages` branch (classic build, no Actions).
- `Gemfile` pins `github-pages ~> 232`, the same Jekyll (3.10) that GitHub Pages runs.
- Local preview: `bundle exec jekyll serve`, then open http://localhost:4000.
- Jekyll 3 rules to keep in mind:
  - Sass is libsass: `@import` only, no `@use`/`@forward`.
  - In `_config.yml`, `exclude:` *replaces* Jekyll's defaults, so the defaults are listed there too. Add new non-site files (notes, tooling) to that list.

## Folder structure

```
_config.yml          Site settings, languages, exclude list
_data/
  i18n/en.yml        UI strings (labels, buttons), English
  i18n/es.yml        Same keys, Spanish
  bio.yml            About: bio paragraphs and photo
  experience.yml     About: experience timeline
  education.yml      About: education block
  stack.yml          About: tech stack groups
  social-media.yml   GitHub and LinkedIn links (footer)
  work-projects.yml  OLD home page cards, removed in Phase 3
  fun-projects.yml   OLD home page cards, removed in Phase 3
_includes/           Reusable HTML pieces
_layouts/            Page templates
assets/css/          Styles (moving to _sass/ in Phase 2)
pages/               One file per project page
uploads/             Images: headers/, cuts/ (thumbnails), one folder per project gallery
main.markdown        Home page
404.md               Not-found page
```

## Layouts and includes

Current (old site, replaced in Phase 2):

| Layout | Used by |
|---|---|
| `default.html` | everything: `<head>`, header, footer, scripts |
| `project.html` | all project pages (inherits `default`) |

| Include | Purpose |
|---|---|
| `contact.html` | Web3Forms contact form |
| `image-gallery.html` | lists the images in a page's `gallery-media-path` folder |
| `scripts.html` | all site JS |
| `about-list.html`, `partner-logos.html` | old home sections, removed in Phase 2 |

*(Phase 2)* New hierarchy: `base` → `home`, `index`, `project`, `about`.

## Content model

### Project front matter

Every project page in `pages/` has these fields. `pages/template.markdown` (unpublished) shows all of them with example values; copy it to start a new page.

| Field | Meaning |
|---|---|
| `layout`, `permalink` | always `project`, and `/projects/<slug>/` |
| `lang` | `en` or `es` |
| `ref` | id shared by the EN and ES version of the same page, e.g. `ikrd` |
| `category` | `work`, `lab` or `art`: decides the index page and detail-block variant |
| `flagship` | `true` for the 4 projects on the home page; leave it out otherwise |
| `card.image` | thumbnail for cards on index pages and home |
| `card.orientation` | optional, `vertical` for portrait thumbnails |
| `card.outcome`, `card.role-tag` | flagships only: one-line outcome and role label on the home cards |
| `title`, `subtitle`, `intro` | page heading; `intro` is also the card's one-line description |
| `header-image` | image of the protected hero (see below) |
| `year`, `event`, `location`, `platform`, `tech`, `team` | existing details |
| `detail.*` | extra detail-block values, see below |
| `gallery-media-path` | folder whose images make the gallery |
| `video`, `publication` | optional |

**Detail block.** Shown at the top of each project page. Which `detail.*` keys exist depends on the category:

| Category | Shown | New keys in `detail:` |
|---|---|---|
| work | year · organisation · my role · team size · platform/stack | `my-role`, `organisation`, `team-size` |
| lab | year · event · my role · team · stack · result | `my-role`, `result` |
| art | year · venue (`event`) · medium (`platform`, `tech`) · my role · collaborators (`team`) | `my-role` |

`detail.*` values are only filled in once Laura has approved them (see `content-proposals/`). Empty keys are not shown.

Other pages (`main.markdown`, `404.md`) have `lang` and `ref` too.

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
- Each page sets `lang` and `ref`. The EN and ES versions of a page share the same `ref`; the language switcher and `hreflang` links find the other version with `site.pages | where: "ref", page.ref`. *(Phase 2)*
- `_config.yml` lists `languages` and `default_lang`, and sets `locale: en_US` for Open Graph. Spanish pages set `locale: es_ES`. *(Phase 4)*
- UI text is never written into layouts. It is read from `site.data.i18n[page.lang]`, e.g. `{{ site.data.i18n[page.lang].nav.about }}`.

### Add a UI string

1. Add the key to `_data/i18n/en.yml` under the right group.
2. Add the same key to `_data/i18n/es.yml`. Both files must always have the same keys.
3. Use it in the layout or include: `{{ site.data.i18n[page.lang].<group>.<key> }}`.

### Add a project page

1. Copy `pages/template.markdown` to `pages/<slug>.markdown` and remove `published: false`.
2. Set `permalink: /projects/<slug>/`, `ref: <slug>`, `category`, and the card image.
3. Put the header image in `uploads/headers/`, the thumbnail in `uploads/cuts/`, and gallery images in `uploads/<slug>/`.
4. Write the page text below the front matter.
5. *(Phase 4)* Add the Spanish version under `/es/projects/<slug>/` with the same `ref`.

## PROTECTED: the project hero

`<div id="project-hero">` on project pages must look and behave exactly as it does today (full details in `AUDIT.md` section 3). Current location:

- Markup: `_layouts/project.html`, the `#project-hero` div. The image comes from each page's `header-image`. Its inline `style="background-image: …"` is the one allowed inline style.
- CSS: `.project-hero-image` in `assets/css/style.scss` (parallax via `background-attachment: fixed`), and its override at ≤1400px in `assets/css/styleMobile.css`.
- Related behaviour, also kept: the header hides while `#project-title-wrapper` is out of view (`_includes/scripts.html`).

*(Phase 2)* These move, unchanged, to `_includes/project-hero.html` and `_sass/components/_project-hero.scss`.
