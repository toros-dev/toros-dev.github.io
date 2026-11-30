<div align="center">

# toros-dev.github.io

**Organization website of toros-dev** — open-source infrastructure for financial data.

[![Live site](https://img.shields.io/badge/live-toros--dev.github.io-blue.svg)](https://toros-dev.github.io)
[![Built with Jekyll](https://img.shields.io/badge/built%20with-Jekyll-CC0000.svg?logo=jekyll&logoColor=white)](https://jekyllrb.com/)
[![Deploy](https://github.com/toros-dev/toros-dev.github.io/actions/workflows/jekyll.yml/badge.svg)](https://github.com/toros-dev/toros-dev.github.io/actions/workflows/jekyll.yml)

</div>

---

## Overview

A static Jekyll site built on the [minima](https://github.com/jekyll/minima) theme, deployed to GitHub Pages by a GitHub Actions workflow. It is the public index for the organization's packages, maintainers, and contribution process.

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

## Structure

```text
.
├── _config.yml              # Site configuration, nav order, plugins, announcement bar
├── _layouts/default.html    # minima's default layout plus the announcement bar
├── _includes/
│   ├── announcement.html    # Bar above the header, driven by _config.yml
│   ├── footer.html          # Four-column footer
│   └── google-analytics.html
├── assets/
│   ├── main.scss            # minima plus brand colours, team and footer styles
│   └── img/                 # Banner, mark, team photos
├── index.md                 # Landing page
├── about.md
├── packages.md
├── team.md
├── contributing.md
├── 404.html
├── favicon.ico
├── robots.txt
└── Gemfile                  # Jekyll and plugin dependencies
```

## Configuration

| Key in `_config.yml` | Effect |
|---|---|
| `header_pages` | Pages in the top navigation, in order |
| `announcement` | Text, link, and on/off switch for the bar above the header |
| `google_analytics` | Unset. Set a GA4 measurement id to enable analytics in production builds |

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
