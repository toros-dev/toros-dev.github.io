---
layout: home
permalink: /
---

<h1 class="home-banner">
  <img src="{{ '/assets/img/toros_dev_banner.png' | relative_url }}" alt="toros-dev" width="520" height="130">
</h1>
<h3 align="center">Open-Source Infrastructure for Financial Data</h3>

<p align="center">
  <em>Typed, tested, citable Python packages that turn public financial disclosures into model-ready structures.</em>
</p>

<p align="center">
  <a href="https://github.com/toros-dev"><img src="https://img.shields.io/badge/toros--dev-181717?style=flat&logo=github&logoColor=white" alt="toros-dev on GitHub"></a>
  <a href="https://github.com/toros-dev/toros"><img src="https://img.shields.io/badge/toros-in%20development-orange?style=flat" alt="toros: in development"></a>
  <a href="https://pypi.org/project/edgar-sec/"><img src="https://img.shields.io/pypi/v/edgar-sec.svg?style=flat&label=edgar-sec" alt="edgar-sec on PyPI"></a>
  <a href="https://pepy.tech/projects/edgar-sec"><img src="https://static.pepy.tech/badge/edgar-sec" alt="edgar-sec downloads"></a>
</p>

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

[**See the packages →**]({{ '/packages/' | relative_url }})

---

### How we build

- **Correctness over convenience.** Full type annotations, `mypy`-clean, specific exception classes, no silent failure.
- **Sync and async as first-class peers.** Strict parity between clients.
- **Reproducibility as a deliverable.** Coverage gates, OpenSSF Best Practices, conda-forge alongside PyPI, DOI-archived releases.
- **Design before code.** The public surface and the layer boundaries are argued out before any implementation exists.

[**Read the principles →**]({{ '/about/' | relative_url }})

---

### Team

The stack is maintained by Nikhil Sunder, John Bernardin, Charlie Tucker, and Jake Schultz.

[**Meet the team →**]({{ '/team/' | relative_url }}) &nbsp;·&nbsp; [**Contribute →**]({{ '/contributing/' | relative_url }})

---

<p align="center">
  <a href="https://github.com/toros-dev/toros/issues"><img src="https://img.shields.io/badge/Open%20an%20issue-181717?style=for-the-badge&logo=github&logoColor=white" alt="Open an issue on GitHub"></a>
  <a href="mailto:{{ site.email }}"><img src="https://img.shields.io/badge/Get%20in%20touch-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>
