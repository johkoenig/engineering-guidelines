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

Uniform names make branches findable; delete-on-merge keeps the repository clean. Branch names are lowercase and carry a prefix. Any prefix is allowed except a
small forbidden list that avoids duplicates: `feat` is not allowed — it must be written `feature` — and `bugfix` is not allowed — it must be `fix`. Branches
opened by dependabot keep their native generated names (for example `dependabot/github_actions/actions/checkout-7.0.1`). Delete-on-merge is enabled: when a pull
request is merged, its branch is deleted automatically. The executable pattern lives in the pinned branch-name check
(.github/workflows/tools/check_branch_name.py).
