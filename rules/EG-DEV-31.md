---
id: EG-DEV-31
title: Issues carry type and area metadata
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Issues carry type and area metadata

Metadata makes issues triageable and findable. Every issue has exactly one native type (Bug, Feature, or Task) and carries at least one type label and, where
applicable, area labels. Type and area are independent metadata layers and are never inferred from each other. Pull requests carry at least one type label from
the same set; automated dependency updates carry the `dependencies` label. Details live in the pinned issue templates and the triage workflow.
