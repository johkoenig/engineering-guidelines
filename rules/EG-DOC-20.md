---
id: EG-DOC-20
title: Each audience has its authoritative document
enforcement: review
binding: MUST
last-change: 2.0.1-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Each audience has its authoritative document

## Purpose

This ensures everyone knows where to jump to. Different audiences need different documents.

## Rule

Each audience has its authoritative document:

| Audience | Document | Location |
|---|---|---|
| All contributors | `AGENTS.md` | Repository root |
| Developers | `CONTRIBUTING.md` | Repository root |
| All contributors & developers | ADRs | `docs/adr/` |
| Users | `README.md` | Repository root |

- A developer should know the developer and user documents
- Every contributor must know the documents for their audience
- The documents **reference each other** in a reference chain instead of replicating content
- `AGENTS.md` contains the repository-specific working rules for all contributors
- How to work is identical for all contributors and therefore lives in `CONTRIBUTING.md` or the ADRs, not duplicated in `AGENTS.md`

## Enforcement

- **Pipeline**: Repository-contract check (`tests/test_repository_contracts.py`) verifies required files exist
- `AGENTS.md` lies at the repository root
- Violations are blocking

## References

- Related: EG-DOC-10 (Documentation has exactly one authoritative location)
