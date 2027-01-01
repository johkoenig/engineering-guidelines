---
id: EG-DEV-21
title: Branches are prefixed and lowercase
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Branches are prefixed and lowercase

## Purpose

Uniform names make branches findable and keep the repository navigable.

## Rule

Branch names are lowercase and carry a prefix:

- **Allowed prefixes**: Any prefix except a small forbidden list
- **Forbidden**: `feat` (must be `feature`), `bugfix` (must be `fix`)
- **Dependabot branches** keep their native generated names (e.g., `dependabot/github_actions/actions/checkout-7.0.1`)

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_branch_name.py` validates branch names
- Violations are blocking

## Examples

### ✅ Good

```text
feature/user-authentication
fix/null-pointer-exception
docs/update-readme
chore/update-dependencies
```

### ❌ Bad

```text
feat/new-feature        # should be "feature/"
bugfix/login-issue      # should be "fix/"
Feature/uppercase       # must be lowercase
```

## References

- Tool: `.github/workflows/tools/check_branch_name.py`
