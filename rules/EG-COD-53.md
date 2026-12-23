---
id: EG-COD-53
title: Failures are classified before fixes
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Failures are classified before fixes

Fixing at the wrong layer wastes effort and hides real defects. Before changing product code, tests, or the verification method, the failure is classified —
product defect, test defect, harness defect, or pre-existing or environmental. Tests are never weakened merely to make a run green.
