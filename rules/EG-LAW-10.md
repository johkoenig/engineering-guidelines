---
id: EG-LAW-10
title: Every repository carries a LICENSE file
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Every repository carries a LICENSE file

## Purpose

Clarity about the conditions under which the project may be used and passed on.

## Rule

Every repository carries a `LICENSE` file at its root that states the project's license in full.

## Enforcement

- **Pipeline**: Repository-contract check (`tests/test_repository_contracts.py`) verifies existence
- Violations are blocking

## Examples

### ✅ Good: full license at the root

```text
LICENSE at the repository root carries the full MIT license text
```

### ❌ Bad: license only referenced, not carried

```text
README.md mentions "MIT licensed", but no LICENSE file exists at the root → repository-contract check fails
```

## References

- Related: EG-LAW-11 (Commentable files carry SPDX headers)
- Related: EG-LAW-21 (THIRD-PARTY-LICENSES.md lists all third-party licenses)
