---
id: EG-COD-20
title: Strict typing is enforced
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Strict typing is enforced

Strict typing surfaces as many errors as possible in the IDE or at compile time instead of at runtime. All code is strictly typed, as strict as the language and
tooling allow: no weak typing, no untyped signatures, and variables carry explicit type annotations wherever inference is not unambiguous. Packages ship their
type information (for example py.typed for Python). Static checks run with the strictest available settings in the IDE and in CI; violations are blocking. For
Python, the pipeline gate .github/workflows/tools/check_strict_typing.py runs mypy --strict (pinned in requirements-ci.txt) over the .github/workflows/tools/
directory (root and template copies) and, in the root repository, the top-level tests/ directory.
