---
id: EG-SEC-21
title: Workflow actions are pinned to commit SHAs
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Workflow actions are pinned to commit SHAs

Pinned commits prevent compromised action repositories from silently changing pipeline code. Every `uses:` reference in workflow files is pinned to a full
commit SHA; mutable tags and branches are forbidden. Local actions (`./…`) are exempt. Enforced by a pipeline check.
