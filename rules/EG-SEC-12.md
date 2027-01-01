---
id: EG-SEC-12
title: Authorship appears only in allowed places
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Authorship appears only in allowed places

## Purpose

Authorship is visible only in a few machine-checkable places; no scattered personal references.

## Rule

In project files, authorship information (names and email addresses of contributors) appears **only** in:

1. **SPDX headers**
2. **AUTHORS.md**
3. **Deciders attribution line** of architecture decision records under `docs/adr/`
4. **Commit metadata and trailers** are exempt

A pipeline check scans project files for the names and email addresses of human contributors (derived from the git author history) and fails on any occurrence
outside these allowed places.

## Enforcement

- **Pipeline**: Pipeline check scans project files for contributor names/emails
- Violations are blocking

## Examples

### ✅ Good: authorship only in allowed places

```text
SPDX-FileCopyrightText header in a source file → allowed
AUTHORS.md entry → allowed
Deciders attribution line in an architecture decision record under docs/adr/ → allowed
commit metadata and trailers → exempt
```

### ❌ Bad: authorship outside the allowed places

```text
contributor name in a README acknowledgement section → authorship scan fails
contributor email address in a source file comment → authorship scan fails
```

## References

- Related: EG-LAW-11 (Commentable files carry SPDX headers)
- Related: EG-LAW-20 (AUTHORS.md names every contributor)
- Related: EG-DEV-40 (Commits disclose the responsible operator)
