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
tooling allow: no weak typing, no untyped signatures. Packages ship their type information (for example py.typed for Python). Static checks run with the
strictest available settings in the IDE and in CI (for example mypy --strict for Python, the corresponding strict tooling for Java); violations are blocking.
