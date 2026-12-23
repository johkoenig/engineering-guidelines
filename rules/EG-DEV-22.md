---
id: EG-DEV-22
title: History is rewritten only outside protected branches
enforcement: pipeline
binding: MUST
last-change: 2026-12-23
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# History is rewritten only outside protected branches

Freedom during creation, control at the gate; history cosmetics are not the goal. History rewrites (rebase, force push) are confined to branches that are not
protected. What counts is the result at the gate: the pull request with passing CI. Enforced by the branch-protection ruleset, verified by the
repository-contract check (tools/test_repository_contracts.py) in CI.
