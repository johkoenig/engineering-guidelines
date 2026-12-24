---
id: EG-COD-60
title: Code is fully documented at every level
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Code is fully documented at every level

Every level is understandable without reading the implementation. Every package, class, method, and field carries a documentation block, and the block is
complete: methods document all input parameters, the return value, and every exception that can be thrown. The documentation describes what the code itself does
— behavior, signatures, constraints — in the idiomatic form of the language (Javadoc, docstrings), with information useful to a developer, not filler. Author or
AI attribution never appears in documentation blocks (EG-SEC-12, EG-LAW-11). TODOs are not allowed in code. For Python, the pipeline gate
.github/workflows/tools/check_docstrings.py enforces this with two pinned scanners over the .github/workflows/tools/ directory (root and template copies) and,
in the root repository, the top-level tests/ directory: ruff with the pydocstyle rules checks presence and format — test methods are exempt from the presence
rule because their descriptive names carry the information, while test modules, classes, and helpers are not exempt — and pydoclint in Google style checks
completeness against the function signature (argument documentation with type hints, return documentation, raises documentation), including one-line docstrings.
