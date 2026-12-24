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
| [jsonschema](https://pypi.org/project/jsonschema/) | CI JSON Schema validation of .eg.yaml (ADR-0003) | MIT | PyPI package jsonschema 4.26.0 |
| [pyyaml](https://pypi.org/project/pyyaml/) | CI YAML parsing of .eg.yaml (ADR-0003) | MIT | PyPI package pyyaml 6.0.4 |
| [types-jsonschema](https://pypi.org/project/types-jsonschema/) | Type stubs for jsonschema (EG-COD-20) | Apache-2.0 | PyPI package types-jsonschema 4.26.0.20261224 |
| [types-PyYAML](https://pypi.org/project/types-PyYAML/) | Type stubs for pyyaml (EG-COD-20) | Apache-2.0 | PyPI package types-PyYAML 6.0.12.20261223 |
