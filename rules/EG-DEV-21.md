---
id: EG-DEV-21
title: Branch names are lowercase and carry a prefix
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Branch names are lowercase and carry a prefix

Uniform names make branches findable; delete-on-merge keeps the repository clean. Branch names are lowercase and carry a prefix: a type from the pinned
commit-lint config (feature written out in full), or an additional allowed prefix — developer initials, dependabot, or vibe. Branches opened by dependabot keep
their native generated names (for example `dependabot/github_actions/actions/checkout-7.0.1`). The type list lives in the commit-lint config and applies to both
commit messages and branch names. Delete-on-merge is enabled: when a pull request is merged, its branch is deleted automatically. The executable pattern lives
in the pinned branch-name check (.github/workflows/tools/check_branch_name.py).
