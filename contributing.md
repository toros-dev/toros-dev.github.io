---
layout: page
title: Contributing
permalink: /contributing/
description: >-
  How to report issues, submit changes, and report vulnerabilities in the
  toros-dev packages.
---

Contributions are welcome on both packages. Each repository's `CONTRIBUTING.md` is the authority for that package; this page is the short version and the index.

| | toros | edgar-sec |
|---|---|---|
| Contributing guide | [CONTRIBUTING.md](https://github.com/toros-dev/toros/blob/main/CONTRIBUTING.md) | [CONTRIBUTING.md](https://github.com/toros-dev/edgar-sec/blob/main/CONTRIBUTING.md) |
| Roadmap | [ROADMAP.md](https://github.com/toros-dev/toros/blob/main/ROADMAP.md) | [ROADMAP.md](https://github.com/toros-dev/edgar-sec/blob/main/ROADMAP.md) |
| Security policy | [SECURITY.md](https://github.com/toros-dev/toros/blob/main/SECURITY.md) | [SECURITY.md](https://github.com/toros-dev/edgar-sec/blob/main/SECURITY.md) |
| Code of conduct | [CODE_OF_CONDUCT.md](https://github.com/toros-dev/toros/blob/main/CODE_OF_CONDUCT.md) | [CODE_OF_CONDUCT.md](https://github.com/toros-dev/edgar-sec/blob/main/CODE_OF_CONDUCT.md) |
| Issues | [toros/issues](https://github.com/toros-dev/toros/issues) | [edgar-sec/issues](https://github.com/toros-dev/edgar-sec/issues) |

---

## Reporting an issue

Search the tracker first, then open an issue with a minimal runnable snippet, expected versus actual behavior, and your environment (OS, Python version, package versions).

For a wrong or missing number in toros, include what is needed to find the fact in the filing: the filer (ticker or CIK), the concept, the period, and the vintage or as-of date selected; the value returned and its lineage; and the value you expected, with the accession number of the filing it appears in.

## Submitting a change

1. Fork the repository and branch from `main` with a prefixed name (`feature/`, `fix/`, `docs/`).
2. Keep the change focused, and run the full test suite locally.
3. Sign off every commit. The projects use the [Developer Certificate of Origin](https://github.com/toros-dev/toros/blob/main/DCO.md); pull requests with unsigned-off commits are not merged.

   ```shell
   git commit -s -m "Add 52/53-week fiscal calendar"
   ```

4. Open a pull request against `main`, fill in the template, and link the issue it resolves. At least one maintainer reviews.

<h2 id="security">Security</h2>

Do not report vulnerabilities through public issues. Use GitHub Security Advisories — the "Report a vulnerability" button under the affected repository's Security tab — or email [{{ site.email }}](mailto:{{ site.email }}).

A wrong number is a bug and belongs in the public tracker. A way to make a package return a wrong number on purpose, without that being visible in the lineage, is a vulnerability.

## Governance

The projects follow a centralized governance model. The project lead, Nikhil Sunder, has final authority on direction, contributions, and dispute resolution. Design discussion happens in the open, in issues and pull requests.
