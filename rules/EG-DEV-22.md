---
id: EG-DEV-22
title: Delete-on-merge is enabled for pull requests
enforcement: repo-config
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Delete-on-merge is enabled for pull requests

## Purpose

When a pull request is merged, its head branch is deleted automatically. The repository stays clean without manual branch cleanup.

## Rule

Delete-on-merge is enabled as a repository setting: merging a pull request deletes its head branch automatically.

## Enforcement

- **Repo-config**: Delete-on-merge is a repository setting verified once against the repository settings (one-time setup — the CI pipeline cannot verify
  repository settings)
- Violations are blocking

## References

- Related: EG-DEV-21 (Branches are prefixed and lowercase)
