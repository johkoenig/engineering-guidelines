---
id: EG-LAW-20
title: AUTHORS.md names every contributor
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AUTHORS.md names every contributor

Credit where credit is due; all contributors are cleanly attributed. Every contributor is named in AUTHORS.md at the repository root. A pipeline check compares
the git author history against AUTHORS.md (`.github/workflows/tools/check_authors.py`, full history via fetch-depth 0): every human contributor must be named
there; bot accounts and AI tool authors are filtered out as tools, not persons.
