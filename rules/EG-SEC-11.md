---
id: EG-SEC-11
title: Only synthetic data is used
enforcement: pipeline
binding: SHOULD
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Only synthetic data is used

## Purpose

No real data enters the project; privacy by design, including AI-generated content.

## Rule

Only **synthetic data** is used:

- No real **personal data**, real names, real email addresses, or real file names
- Applies at **any level**: code, tests, logs, configuration, documentation, commit messages, or issue and pull request texts
- This applies in particular to **AI-generated content**
- **Exempt**: Authorship information and AI-attribution trailers (EG-SEC-12, EG-DEV-40)

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_pii.py` scans git-tracked text files for personal email addresses and phone numbers; synthetic domains (example
  domains, GitHub noreply) and AI-attribution lines (EG-DEV-40) are exempt, and lines can carry the `pii-scan: allow` pragma for synthetic fixtures
- Authorship information remains exempt (EG-SEC-12)
- Violations are blocking

## Examples

### ✅ Good

```python
# Synthetic test data
user = {"name": "Test User", "email": "test@example.com"}
```

### ❌ Bad

```python
# Real personal data
user = {"name": "John Doe", "email": "john.doe@company.com"}  # pii-scan: allow (synthetic example)
```

## References

- Related: EG-SEC-10 (Secrets are provided only via secured channels)
- Related: EG-SEC-12 (Authorship appears only in allowed places)
