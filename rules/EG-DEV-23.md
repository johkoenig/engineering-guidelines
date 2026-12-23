---
id: EG-DEV-23
title: Pull request branches run on the latest main
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Pull request branches run on the latest main

Pull requests always run on the latest main, so there are no surprises at merge time. Pull request branches always run on the latest main. When main advances,
the branch is rebased or main is merged into the branch.
