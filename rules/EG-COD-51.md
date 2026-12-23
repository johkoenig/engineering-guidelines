---
id: EG-COD-51
title: Code coverage is at least 80 percent
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Code coverage is at least 80 percent

Uncovered code is untested code; the floor secures a minimum test density, earned through focused tests rather than repetition. CI enforces a minimum code
coverage of 80 percent; below that the pipeline fails. Coverage gains come from focused tests, not from repeated testing of the same behavior.
