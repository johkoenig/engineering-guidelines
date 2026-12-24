---
id: EG-LAW-21
title: THIRD-PARTY-LICENSES.md lists all third-party licenses
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# THIRD-PARTY-LICENSES.md lists all third-party licenses

All third-party content and its licenses are documented in one place. THIRD-PARTY-LICENSES.md at the repository root lists all third-party content the project
relies on — dependencies and external sources — each with its license and provenance. Adapted third-party text carries an attribution with source and license.
Existence and completeness are enforced in CI: the repository-contract check (.github/workflows/tools/test_repository_contracts.py) verifies existence, and
.github/workflows/tools/check_third_party_licenses.py verifies that every dependency declared in a requirements manifest is listed in the file.
