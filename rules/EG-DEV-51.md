---
id: EG-DEV-51
title: Issue and pull request templates are provided
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Issue and pull request templates are provided

## Purpose

Uniform issue and pull request templates make submissions complete and triageable.

## Rule

Issue and pull request templates are provided:

- Issue templates in `.github/ISSUE_TEMPLATE/`
- Pull request template at `.github/PULL_REQUEST_TEMPLATE.md`
- Templates guide contributors to provide necessary information

## Enforcement

- **Pipeline**: Repository-contract check (`tests/test_repository_contracts.py`) verifies existence
- Violations are blocking

## Examples

### ✅ Good: templates present and guiding

```text
.github/ISSUE_TEMPLATE/ contains a bug report template that asks for steps to reproduce
.github/PULL_REQUEST_TEMPLATE.md asks for summary, verification evidence, and checklist
```

### ❌ Bad: missing templates

```text
.github/ISSUE_TEMPLATE/ absent → repository-contract check fails
pull request without the template structure → summary and verification evidence missing
```

## References

- Related: EG-DEV-30 (Pull requests reference issues unless explicitly exempt)
- Related: EG-DEV-31 (Issues carry type and area metadata)
