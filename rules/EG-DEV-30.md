---
id: EG-DEV-30
title: Every pull request references an issue
enforcement: pipeline
binding: SHOULD
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Every pull request references an issue

Every change is bound to a discussed issue, which keeps it traceable. Every pull request references the issue or issues it resolves, for example `Closes #42`. A
pull request may resolve more than one issue. Few exceptions exist for trivial fixes that cannot reasonably be discussed first (for example typos); such a pull
request is marked as trivial in the pull request — for example with a label or a note in the body — and the reason is stated there. Enforced by a pull-request
body check in CI (`.github/workflows/tools/check_pr_issue_ref.py`): the body must contain an issue reference; pull requests opened by dependabot are exempt.
