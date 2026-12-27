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
| [mypy](https://pypi.org/project/mypy/) | CI strict typing gate (EG-COD-20) | MIT | PyPI package mypy 2.5.0 |
| [ruff](https://pypi.org/project/ruff/) | CI docstring presence and format lint (EG-COD-60) | MIT | PyPI package ruff 0.17.8 |
| [pydoclint](https://pypi.org/project/pydoclint/) | CI docstring completeness lint (EG-COD-60) | MIT | PyPI package pydoclint 0.12.0 |
| [jsonschema](https://pypi.org/project/jsonschema/) | CI JSON Schema validation of .eg.yaml (ADR-0003) | MIT | PyPI package jsonschema 4.26.0 |
| [pyyaml](https://pypi.org/project/pyyaml/) | CI YAML parsing of .eg.yaml (ADR-0003) | MIT | PyPI package pyyaml 6.0.4 |
| [semver](https://pypi.org/project/semver/) | SemVer validation and precedence of the root rule-metadata and release-tag tools | BSD-3-Clause | PyPI package semver 3.2.2 |
| [packaging](https://pypi.org/project/packaging/) | PEP 440 validation and precedence of the root release-tag tool (EG-DEV-11 dual-scheme versions) | Apache-2.0 OR BSD-2-Clause | PyPI package packaging 26.4 |
| [types-jsonschema](https://pypi.org/project/types-jsonschema/) | Type stubs for jsonschema (EG-COD-20) | Apache-2.0 | PyPI package types-jsonschema 4.26.0.20261224 |
| [types-PyYAML](https://pypi.org/project/types-PyYAML/) | Type stubs for pyyaml (EG-COD-20) | Apache-2.0 | PyPI package types-PyYAML 6.0.12.20261223 |
| [markdown-it-py](https://pypi.org/project/markdown-it-py/) | CommonMark parser for the rule example fence contract test | MIT | PyPI package markdown-it-py 4.3.0 |
| [mdurl](https://pypi.org/project/mdurl/) | URL utility dependency of markdown-it-py | MIT | PyPI package mdurl 0.1.2 |
