<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Third-party licenses

Inventory of external sources this repository draws on. No text was copied verbatim; the guideline references contributed patterns only (rule IDs, enforcement
annotations).

| Source | Used for | License |
|---|---|---|
| [C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines) | Rule-ID and enforcement-annotation pattern | Custom license of the Standard C++ Foundation (internal-use grant); pattern only, no text copied |
| [18F development guide](https://github.com/18F/development-guide) | Engineering-practices reference | CC0-1.0 (public domain) |
| [JetBrains Go modern guidelines](https://github.com/JetBrains/go-modern-guidelines) | Modern style reference | Apache-2.0 |

## Dependencies

Python packages the CI toolchain installs, pinned in [requirements-ci.txt](requirements-ci.txt). Licenses verified against the packages' published metadata.

| Package | Used for | License | Provenance |
|---|---|---|---|
| [mdformat](https://pypi.org/project/mdformat/) | CI Markdown formatter | MIT | PyPI package mdformat 1.0.0 |
| [mdformat-gfm](https://pypi.org/project/mdformat-gfm/) | CI Markdown formatter GFM plugin | MIT | PyPI package mdformat-gfm 1.0.0 |
| [mdformat-frontmatter](https://pypi.org/project/mdformat-frontmatter/) | CI Markdown formatter frontmatter plugin | MIT | PyPI package mdformat-frontmatter 2.3.0 |
| [coverage](https://pypi.org/project/coverage/) | CI coverage measurement | Apache-2.0 | PyPI package coverage 7.18.0 |
| [pip-audit](https://pypi.org/project/pip-audit/) | CI dependency vulnerability audit (EG-SEC-32) | Apache-2.0 | PyPI package pip-audit 2.10.1 |
