---
id: EG-DEV-20
title: Protected branches preserve history and require pull requests
enforcement: repo-config
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Protected branches preserve history and require pull requests

## Purpose

main is the gate; nothing unchecked reaches main. This ensures main is never broken.

## Rule

- Protected branches, including `main`, reject direct pushes, force pushes, and other history rewrites
- Every change to a protected branch goes through a **pull request** with passing CI
- Merging before a green run is **forbidden**
- Rebase and force push are allowed on unprotected feature branches; what counts is the result at the gate: the pull request with passing CI
- After merging to main, only the build must pass — the full test suite does not re-run on main

## Enforcement

- **Repo-config**: Branch-protection rulesets on the protected branches enforce the prohibitions; verified once against the repository settings (one-time setup
  — the CI pipeline cannot verify repository settings)
- Violations are blocking

## Examples

### ✅ Good: pull request with green CI

```text
feature/user-auth → pull request → all gates green → merge into main
main rejects direct pushes, force pushes, and other history rewrites
```

### ❌ Bad: bypassing the gate

```text
direct push to main → rejected
merge while CI is red → forbidden
force push to main → rejected (history rewrite)
```

## References

- Related: EG-DEV-23 (Pull request branches run on the latest main)
- Related: EG-DEV-50 (Every pull request runs the pipeline gates)
