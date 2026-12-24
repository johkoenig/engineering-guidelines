<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Third-party licenses

Inventory of external sources this project draws on, with their licenses.

## Dependencies

Python packages the CI toolchain installs, pinned in [requirements-ci.txt](requirements-ci.txt). Licenses verified against the packages' published metadata.

| Package | Used for | License | Provenance |
|---|---|---|---|
| [mypy](https://pypi.org/project/mypy/) | CI strict typing gate (EG-COD-20) | MIT | PyPI package mypy 2.5.0 |
| [ruff](https://pypi.org/project/ruff/) | CI docstring presence and format lint (EG-COD-60) | MIT | PyPI package ruff 0.17.8 |
| [pydoclint](https://pypi.org/project/pydoclint/) | CI docstring completeness lint (EG-COD-60) | MIT | PyPI package pydoclint 0.12.0 |
