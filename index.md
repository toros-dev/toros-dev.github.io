---
layout: home
permalink: /
hero_title: Open-source infrastructure for financial data
hero_lede: >-
  Typed, tested, citable Python packages that turn public financial
  disclosures into model-ready structures.
hero_links:
  - label: GitHub
    url: https://github.com/toros-dev
  - label: toros
    url: https://github.com/toros-dev/toros
  - label: edgar-sec
    url: https://github.com/toros-dev/edgar-sec
  - label: edgar-sec docs
    url: https://toros-dev.github.io/edgar-sec/
---

**toros-dev** is a research-oriented engineering group building open-source infrastructure for financial data acquisition, representation, and analysis.

Financial disclosure data is public, structured in principle, and nearly unusable in practice. Comparable facts sit buried under inconsistent XBRL taxonomies, reporting regimes shift across filings and companies, and most research code that touches this data is written once per paper and thrown away. We build the alternative: installable, typed, tested, documented packages that turn heterogeneous disclosures into reliable, reproducible, model-ready structures.

---

### The stack

The stack separates concerns by layer. **Acquisition** handles retrieval, rate limiting, and parsing from primary sources. **Representation** gives that data enforced semantics and performs no network I/O of its own.

| Layer | Project | Role | Status |
|---|---|---|---|
| Acquisition | [`edgar-sec`](https://github.com/toros-dev/edgar-sec) | SEC EDGAR REST API client, sync and async | Released |
| Representation | [`toros`](https://github.com/toros-dev/toros) | Point-in-time financial statements on a concept × period × vintage cube | Pre-alpha |

Downstream, [`cultivars-data`](https://github.com/nikhilxsunder/cultivars-data) installs both alongside [`fedfred`](https://github.com/nikhilxsunder/fedfred) as the data layer of the cultivars econometrics stack.

[**See the packages**]({{ '/packages/' | relative_url }})

---

### How we build

- **Correctness over convenience.** Full type annotations, `mypy`-clean, specific exception classes, no silent failure.
- **Sync and async as first-class peers.** Strict parity between clients.
- **Reproducibility as a deliverable.** Coverage gates, OpenSSF Best Practices, conda-forge alongside PyPI, DOI-archived releases.
- **Design before code.** The public surface and the layer boundaries are argued out before any implementation exists.

[**Read the principles**]({{ '/about/' | relative_url }})

---

### Team

The stack is maintained by Nikhil Sunder, John Bernardin, Charlie Tucker, and Jake Schultz.

[**Meet the team**]({{ '/team/' | relative_url }}) &nbsp; [**Contribute**]({{ '/contributing/' | relative_url }})

---

[Open an issue](https://github.com/toros-dev/toros/issues){: .btn } &nbsp; [Get in touch](mailto:{{ site.email }}){: .btn }
