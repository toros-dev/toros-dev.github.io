---
layout: page
title: Packages
permalink: /packages/
description: >-
  The toros-dev stack: edgar-sec, a typed sync and async client for the SEC
  EDGAR API, and toros, point-in-time financial statements on a concept x
  period x vintage cube.
---

Open-source Python infrastructure for financial disclosure data, built as one stack with a hard boundary between its layers: the acquisition library talks to the SEC and returns typed objects, and the representation library reads those objects and performs no network I/O of its own. Each package is independently useful and has its own repository, documentation, and release cycle.

| Layer | Project | Python | Status |
|---|---|---|---|
| Acquisition | [`edgar-sec`](#edgar-sec) — SEC EDGAR REST API client | 3.9+ | Released |
| Representation | [`toros`](#toros) — point-in-time financial statements | 3.12+ | Pre-alpha |

---

<h2 id="edgar-sec">edgar-sec</h2>

<div align="center">
  <img src="https://raw.githubusercontent.com/toros-dev/edgar-sec/main/assets/exported/edgar-sec_banner.png" alt="edgar-sec banner">
</div>

<p align="center">
  <a href="https://www.bestpractices.dev/projects/10210"><img src="https://www.bestpractices.dev/projects/10210/badge" alt="OpenSSF Best Practices"></a>
  <a href="https://codecov.io/gh/toros-dev/edgar-sec"><img src="https://codecov.io/gh/toros-dev/edgar-sec/graph/badge.svg" alt="Coverage"></a>
  <a href="https://pypi.org/project/edgar-sec/"><img src="https://img.shields.io/pypi/v/edgar-sec.svg" alt="PyPI version"></a>
  <a href="https://pypi.org/project/edgar-sec/"><img src="https://img.shields.io/pypi/pyversions/edgar-sec.svg" alt="Python versions"></a>
  <a href="https://github.com/toros-dev/edgar-sec/blob/main/LICENSE"><img src="https://img.shields.io/pypi/l/edgar-sec.svg" alt="License"></a>
  <a href="https://pepy.tech/projects/edgar-sec"><img src="https://static.pepy.tech/badge/edgar-sec" alt="PyPI Downloads"></a>
  <a href="https://anaconda.org/conda-forge/edgar-sec"><img src="https://anaconda.org/conda-forge/edgar-sec/badges/downloads.svg" alt="Conda Downloads"></a>
</p>

> **A feature-rich Python package for interacting with the US Securities and Exchange Commission API: EDGAR.**

edgar-sec is a fully typed Python SDK for the SEC EDGAR REST API. It covers submissions, company concepts, company facts, frames, and CIK/ticker resolution through a small public front door, and returns every response as a typed dataclass rather than a raw dict. Synchronous and asynchronous clients are kept in strict parity, a built-in rate limiter respects EDGAR's fair-access rules, and local caching is optional.

It is the acquisition layer of the stack: toros builds its fact table from the `CompanyFacts` object that edgar-sec returns.

```shell
pip install edgar-sec
```

```python
import edgar_sec as ed

edgar = ed.EdgarAPI()

cik = ed.EdgarHelpers.get_cik(ticker="AAPL")
submissions = edgar.get_submissions(ticker="AAPL")
facts = edgar.get_company_facts(ticker="AAPL")
```

The async client is the same surface behind one attribute:

```python
edgar = ed.EdgarAPI().Async
facts = await edgar.get_company_facts(ticker="AAPL")
```

[Docs](https://toros-dev.github.io/edgar-sec/) · [PyPI](https://pypi.org/project/edgar-sec/) · [conda-forge](https://anaconda.org/conda-forge/edgar-sec) · [GitHub](https://github.com/toros-dev/edgar-sec)

---

<h2 id="toros">toros</h2>

<div align="center">
  <img src="https://raw.githubusercontent.com/toros-dev/toros/main/assets/exported/toros_banner.png" alt="toros banner">
</div>

<p align="center">
  <img src="https://img.shields.io/badge/status-pre--alpha-orange.svg" alt="Status: pre-alpha">
  <a href="https://github.com/toros-dev/toros"><img src="https://img.shields.io/github/last-commit/toros-dev/toros.svg" alt="Last commit"></a>
  <a href="https://pypi.org/project/toros/"><img src="https://img.shields.io/pypi/v/toros.svg?include_prereleases" alt="PyPI version"></a>
  <a href="https://github.com/toros-dev/toros/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
</p>

> **Point-in-time financial statements for Python: every XBRL fact on one concept × period × vintage cube, with the tag lineage that produced it.**

**Pre-alpha.** `toros` `0.0.1` on PyPI reserves the name and contains no code. What follows describes the design the first alpha is being built to; nothing below is importable yet.

toros is a typed representation layer for XBRL financial data. It takes what a company reported to the SEC and returns one object: a cube indexed by concept, period, and vintage, in which every cell is a fact record (value, units, as-filed tag, accession, form, filing date) rather than a bare number. A financial statement is a slice of the cube, a line item is a time series through it, and a restatement is a second vintage of a cell that already existed.

Two problems make that harder than a pivot. Tags do not live forever: the us-gaap taxonomy deprecates, splits, and merges elements from one annual release to the next, so a single economic line item is spread across several tags over a filer's history. And the same period is reported more than once, sometimes with a different value. toros resolves the first with a versioned concept map and keeps the second as an axis.

| Commitment | What it means |
|---|---|
| The fact table is the record; the cube is a view | One row per reported fact, with the three-dimensional view materialized on demand. Any cell traces back to exactly one row, or to the rows it was derived from |
| Vintage is an axis, never an overwrite | A value reported again in a later filing adds a coordinate. "Latest", "as first reported", and "as of a date" are selections the caller declares |
| Every number names the tag and the filing that produced it | Resolution to a canonical concept runs through a versioned map and an ordered conflict policy, both readable as data. Where the policy cannot rank two facts, toros raises instead of choosing |

The target API, from the repository README:

```python
import edgar_sec as ed
from toros.cube import FactCube

edgar = ed.EdgarAPI()
facts = edgar.get_company_facts(ticker="AAPL")

cube = FactCube.from_company_facts(facts)
revenue = cube.series("Revenue", frequency="quarterly")   # latest vintage of every period
revenue.lineage()                                          # as-filed tag, accession and form behind each value

then = cube.as_of("2018-11-05")                            # only filings on file that day
```

The first alpha builds on the SEC's `companyfacts` endpoint, which fixes its scope: facts tagged in a standard taxonomy and reported for the entity as a whole. Segment and other dimensional facts, company extension tags, and the `decimals` attribute are out of scope until toros can read instance documents directly.

[GitHub](https://github.com/toros-dev/toros) · [Roadmap](https://github.com/toros-dev/toros/blob/main/ROADMAP.md) · [PyPI](https://pypi.org/project/toros/)

---

## Downstream

| Package | Maintainer | Relation to the stack |
|---|---|---|
| [`cultivars-data`](https://github.com/nikhilxsunder/cultivars-data) | Nikhil Sunder | Data layer of cultivars; installs `toros` and `edgar-sec` alongside [`fedfred`](https://github.com/nikhilxsunder/fedfred) |
