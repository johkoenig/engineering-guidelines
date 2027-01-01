---
id: EG-DEV-23
title: Pull request branches run on the latest main
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Pull request branches run on the latest main

## Purpose

Pull requests always run on the latest main, so there are no surprises at merge time.

## Rule

Pull request branches always run on the latest main:

- When `main` advances, the branch is **rebased** or `main` is **merged** into the branch
- This ensures the pull request can be merged cleanly
- Prevents merge conflicts at merge time

## Enforcement

- **Pipeline**: CI checks that the branch is up-to-date with main before merge
- Merge is blocked if the branch is behind main

## Examples

### ✅ Good: branch runs on the latest main

```text
main advances → feature branch is rebased onto the latest main (or main is merged into the branch)
CI runs on the updated branch head → green → merge is clean
```

### ❌ Bad: merging a branch that is behind main

```text
main has advanced, the feature branch still sits on an old main → merge blocked until the branch is up to date
```

## References

- Related: EG-DEV-20 (Protected branches require pull requests and reject history rewrites)
