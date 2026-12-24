---
id: EG-LAW-10
title: Every repository carries a LICENSE file
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Every repository carries a LICENSE file

Clarity about the conditions under which the project may be used and passed on. Every repository carries a LICENSE file at its root that states the project's
license in full. Existence is enforced by the repository-contract check (.github/workflows/Tools/test_repository_contracts.py) in CI.
