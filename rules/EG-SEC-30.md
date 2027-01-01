---
id: EG-SEC-30
title: Vulnerabilities have a confidential reporting channel
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Vulnerabilities have a confidential reporting channel

## Purpose

Reporters find a confidential way to report vulnerabilities, without public pressure.

## Rule

Every repository has a `SECURITY.md` that describes a **confidential channel** for vulnerability reports:

- The channel form (platform-private reporting, security mailbox, or equivalent) is pinned per platform by the project owner
- Existence is enforced by the repository-contract check

## Enforcement

- **Pipeline**: Repository-contract check (`tests/test_repository_contracts.py`) verifies existence
- Violations are blocking

## Examples

### ✅ Good: confidential channel documented

```text
SECURITY.md at the repository root describes the platform's private vulnerability reporting channel
```

### ❌ Bad: no confidential channel

```text
no SECURITY.md at the repository root → repository-contract check fails
SECURITY.md points only to the public issue tracker → no confidential channel, rejected in review
```

## References

- Related: EG-SEC-20 (State-of-the-art security scanning runs in the pipeline)
