<div align="center">

# toros-dev.github.io

**Organization website of toros-dev** — open-source infrastructure for financial data.

[![Live site](https://img.shields.io/badge/live-toros--dev.github.io-blue.svg)](https://toros-dev.github.io)
[![Built with Jekyll](https://img.shields.io/badge/built%20with-Jekyll-CC0000.svg?logo=jekyll&logoColor=white)](https://jekyllrb.com/)
[![Deploy](https://github.com/toros-dev/toros-dev.github.io/actions/workflows/jekyll.yml/badge.svg)](https://github.com/toros-dev/toros-dev.github.io/actions/workflows/jekyll.yml)

</div>

---

## Overview

A static Jekyll site that uses the [minima](https://github.com/jekyll/minima) theme for its base layouts and its own stylesheet, deployed to GitHub Pages by a GitHub Actions workflow. It is the public index for the organization's packages, maintainers, and contribution process.

| Page | Path | Contents |
|---|---|---|
| Home | `/` | Landing page and stack overview |
| About | `/about/` | The problem, the stack, engineering principles, contact |
| Packages | `/packages/` | `edgar-sec` and `toros` |
| Team | `/team/` | Maintainers |
| Contributing | `/contributing/` | Issues, pull requests, security reporting, governance |

Package documentation is not part of this site. It is published by each package's repository as a project site under the same domain (`/edgar-sec/`, and `/toros/` once it exists), so no page here may use either of those permalinks.

## Local development

Requires Ruby 3.x and Bundler.

```shell
git clone https://github.com/toros-dev/toros-dev.github.io.git
cd toros-dev.github.io
bundle install
bundle exec jekyll serve --livereload
```

The site builds to `_site/` and serves at `http://localhost:4000`.

To update dependencies:

```shell
bundle update
bundle exec jekyll serve   # verify before committing Gemfile.lock
```

## Design

The identity is built from the toros-dev mark and from what the packages do.

| Element | Choice | Why |
|---|---|---|
| Colour | Two navies and one orange, sampled from the mark | Navy is the ink and the dark ground. Orange is the line colour: rules, underlines, focus rings, the selected state. It is 3.5:1 on the paper, so it is never used for body-size text |
| Display type | Quicksand Bold | The face the logo is drawn in. The header wordmark is typeset, not an image, so it follows the colour scheme |
| Text type | Atkinson Hyperlegible Next and Mono | Built so that no character is mistaken for another, which is what an accession number or an XBRL tag needs |
| Hero | The fact cube | An isometric concept × period × vintage cube, drawn to the mark. Four radio inputs show the whole cube, a statement, a series and an as-of view. CSS only, no script |
| Tables | Statement ruling | One rule under the column heads, hairlines between rows, a double rule to close |

Light and dark schemes follow the reader's system setting. Fonts are self-hosted latin subsets under the SIL Open Font License; the licences are in `assets/fonts/`.

The cube artwork is generated. After changing its geometry, regenerate and commit the three files it writes:

```shell
python tools/gen_cube.py
```

## Structure

```text
.
├── _config.yml              # Site configuration, nav order, plugins, announcement bar
├── _layouts/
│   ├── default.html         # Page shell: announcement, header, hero on the home page, footer
│   └── page.html            # Title plus content, for every page but the home page
├── _includes/
│   ├── head.html            # Meta, icons, font preloads, stylesheet
│   ├── header.html          # Mark, wordmark and navigation
│   ├── hero.html            # Home hero: title, lede, links, fact cube
│   ├── fact-cube.html       # The cube's inputs, controls and captions
│   ├── cube-figure.svg      # Generated: the 27 cubelets
│   ├── cube-mark.svg        # Generated: the mark
│   ├── wordmark.html        # The typeset toros-dev wordmark
│   ├── announcement.html    # Bar above the header, driven by _config.yml
│   ├── footer.html          # Four-column footer
│   └── google-analytics.html
├── assets/
│   ├── main.scss            # The whole stylesheet; minima supplies layouts only
│   ├── fonts/               # Self-hosted fonts and their licences
│   └── img/                 # Banner, mark, social card, team photos
├── tools/gen_cube.py        # Generates the cube SVGs and favicon.svg
├── index.md                 # Landing page; hero text and links are front matter
├── about.md
├── packages.md
├── team.md
├── contributing.md
├── 404.html
├── favicon.ico              # Raster fallback
├── favicon.svg              # Generated
├── apple-touch-icon.png
├── robots.txt
└── Gemfile                  # Jekyll and plugin dependencies
```

## Configuration

| Key in `_config.yml` | Effect |
|---|---|
| `header_pages` | Pages in the top navigation, in order |
| `announcement` | Text, link, and on/off switch for the bar above the header |
| `google_analytics` | GA4 measurement id; analytics load in production builds only |
| `defaults.values.image` | Social preview image used by every page |

## Plugins

| Plugin | Purpose |
|---|---|
| `jekyll-feed` | Atom feed; required by minima's `head.html` |
| `jekyll-seo-tag` | Meta tags, Open Graph, JSON-LD structured data |
| `jekyll-sitemap` | `sitemap.xml` for search indexing |
| `jekyll-redirect-from` | Permalink redirects, for when a page is renamed |

## Deployment

Pushes to `main` build and deploy through `.github/workflows/jekyll.yml`. The repository's Pages source must be set to **GitHub Actions** (Settings → Pages → Build and deployment).

## Related

- [`toros`](https://github.com/toros-dev/toros) — point-in-time financial statements on a concept × period × vintage cube
- [`edgar-sec`](https://github.com/toros-dev/edgar-sec) — SEC EDGAR REST API client

## License

Site content © 2026 toros-dev. Source code available under the [MIT License](LICENSE).
