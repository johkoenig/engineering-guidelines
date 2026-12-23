---
id: EG-SEC-31
title: Dependency updates are automated
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Dependency updates are automated

Automated, grouped updates keep dependencies current without a flood of pull requests. An automatic dependency updater (for example Dependabot) is mandatory and
runs at least weekly, creating pull requests. Updates are grouped per ecosystem: minor and patch updates of one ecosystem go into a single pull request, major
updates stay separate. Schedule and grouping are pinned in the updater configuration (for example `.github/dependabot.yml`) and checked in CI.
