---
id: EG-LAW-21
title: THIRD-PARTY-LICENSES.md lists all third-party licenses
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# THIRD-PARTY-LICENSES.md lists all third-party licenses

## Purpose

All third-party content and its licenses are documented in one place.

## Rule

`THIRD-PARTY-LICENSES.md` at the repository root lists all third-party content the project relies on:

- **Dependencies** and **external sources**
- Each with its **license** and **provenance**
- Adapted third-party text carries an **attribution** with source and license

## Enforcement

- **Pipeline**:
  - Repository-contract check (`tests/test_repository_contracts.py`) verifies existence
  - `.github/workflows/tools/check_third_party_licenses.py` verifies that every dependency declared in a requirements manifest is listed in the file
- Violations are blocking

## Examples

### ✅ Good: complete third-party listing

```text
- example-lib 1.4.2 — MIT — declared in the requirements manifest (dependency with license and provenance)
- example-fixture.txt — Apache-2.0 — adapted from an upstream source, attribution with source and license recorded next to the fixture
```

### ❌ Bad: unlisted dependency

```text
the requirements manifest declares a dependency that has no entry in THIRD-PARTY-LICENSES.md → pipeline check fails
```

## References

- Tool: `.github/workflows/tools/check_third_party_licenses.py`
- Related: EG-LAW-22 (Third-party licenses are compatible with the repository license)
